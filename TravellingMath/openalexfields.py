import os
import json
import time
import logging
import hashlib
from datetime import datetime, timezone
from pathlib import Path

import requests
import pandas as pd
from tqdm import tqdm





# ============================================================
# 1. CONFIGURATION - key in previous cells
# ============================================================


START_YEAR = 1980
END_YEAR = 2025

YEARS = range(START_YEAR, END_YEAR + 1)

# Use four model families.
# Replace the three placeholders with your actual models.

MODELS = {
    "CLR": {
        "query_id": "clr_v1",
        "search": (
            '("centered log-ratio" OR '
            '"centered log ratio" OR '
            '"centre log-ratio" OR '
            '"CLR transformation" OR '
            '"CLR transform")'
        )
    },

    "MODEL_2": {
        "query_id": "model2_v1",
        "search": '"MODEL 2 SEARCH EXPRESSION"'
    },

    "MODEL_3": {
        "query_id": "model3_v1",
        "search": '"MODEL 3 SEARCH EXPRESSION"'
    },

    "MODEL_4": {
        "query_id": "model4_v1",
        "search": '"MODEL 4 SEARCH EXPRESSION"'
    }
}

# Eligibility filters.
# Both model and baseline queries use these EXACT filters.
#
# Add additional restrictions here if required.
# Example:
# ELIGIBILITY_FILTERS = ["type:article|preprint"]
#
# Leave empty to include all works in the default OpenAlex corpus.

ELIGIBILITY_FILTERS = []

# OpenAlex corpus and record eligibility settings.
COMMON_PARAMS = {}


GROUP_BY = "primary_topic.field.id:include_unknown"

OUTPUT_DIR = Path("openalex_traveling_mathematics")

RAW_DIR = OUTPUT_DIR / "raw_json"
LOG_DIR = OUTPUT_DIR / "logs"

for directory in [RAW_DIR, LOG_DIR]:
    directory.mkdir(parents=True, exist_ok=True)

RETRIEVAL_TIMESTAMP = datetime.now(
    timezone.utc
).isoformat()

# Request configuration
PER_PAGE = 200
MAX_RETRIES = 5
REQUEST_DELAY = 0.5


# ============================================================
# 2. LOGGING
# ============================================================

logging.basicConfig(
    filename=LOG_DIR / "retrieval.log",
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s"
)

session = requests.Session()

session.headers.update({
    "Authorization": f"Bearer {API_KEY}",
    "User-Agent": "TravelingMathematicsResearch/1.0"
})


# ============================================================
# 3. QUERY IDENTIFICATION
# ============================================================

def make_query_id(query_type, model_id, year):

    identifier = f"{query_type}_{model_id}_{year}"

    return identifier.replace("/", "_")


def save_json(data, path):

    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)


# ============================================================
# 4. API REQUEST WITH RETRIES
# ============================================================

def request_openalex(params):

    for attempt in range(MAX_RETRIES):

        try:

            response = session.get(
                API_URL,
                params=params,
                timeout=90
            )

            if response.status_code == 429:

                wait = int(
                    response.headers.get("Retry-After", 5)
                )

                logging.warning(
                    f"Rate limited. Waiting {wait} seconds."
                )

                time.sleep(wait)
                continue

            response.raise_for_status()

            return response.json()

        except requests.RequestException as error:

            logging.warning(
                f"Attempt {attempt + 1}: {error}"
            )

            if attempt == MAX_RETRIES - 1:
                raise

            time.sleep(2 ** attempt)

    raise RuntimeError("Maximum retries exceeded.")


# ============================================================
# 5. RETRIEVE GROUPED COUNTS
# ============================================================

def retrieve_grouped_counts(
    query_id,
    year,
    model_id=None,
    search_expression=None
):

    query_type = "model" if model_id else "baseline"

    raw_prefix = f"{query_id}"

    # Resume only if all existing pages were previously saved
    # and validated. Otherwise, execute the query again.

    page_number = 0
    cursor = "*"

    all_groups = []
    raw_pages = []

    returned_total = None
    timed_out = False

    try:

        while cursor:

            page_number += 1

            filters = (
                ELIGIBILITY_FILTERS
                + [f"publication_year:{year}"]
            )

            params = {
                **COMMON_PARAMS,
                "filter": ",".join(filters),
                "group_by": GROUP_BY,
                "per_page": PER_PAGE,
                "cursor": cursor
            }

            if search_expression:
                params["search"] = search_expression

            data = request_openalex(params)

            raw_path = RAW_DIR / (
                f"{raw_prefix}_page{page_number:03d}.json"
            )

            save_json(data, raw_path)

            raw_pages.append(str(raw_path))

            meta = data.get("meta", {})

            if returned_total is None:
                returned_total = meta.get("count")

            elif meta.get("count") != returned_total:

                raise ValueError(
                    "Inconsistent meta.count across pages."
                )

            if meta.get("timed_out", False):
                timed_out = True

            groups = data.get("group_by", [])

            all_groups.extend(groups)

            cursor = meta.get("next_cursor")

            if not cursor:
                break

            time.sleep(REQUEST_DELAY)

        # ----------------------------------------
        # VALIDATION
        # ----------------------------------------

        grouped_total = sum(
            int(group["count"])
            for group in all_groups
        )

        groups_count = len(all_groups)

        unique_keys = [
            group["key"]
            for group in all_groups
        ]

        duplicate_groups = (
            len(unique_keys) != len(set(unique_keys))
        )

        complete = (
            not timed_out
            and returned_total is not None
            and grouped_total == returned_total
            and not duplicate_groups
        )

        if timed_out:
            status = "incomplete_timeout"

        elif duplicate_groups:
            status = "incomplete_duplicate_groups"

        elif grouped_total != returned_total:
            status = "incomplete_count_mismatch"

        else:
            status = "successful"

        # ----------------------------------------
        # EXTRACT FIELD COUNTS
        # ----------------------------------------

        records = []

        for group in all_groups:

            field_id = group.get("key")

            field_name = group.get(
                "key_display_name"
            )

            if field_id == "unknown":

                field_id = "unknown"
                field_name = "Unclassified"

            elif field_id:

                field_id = field_id.split("/")[-1]

            records.append({

                "model_id": model_id,
                "query_id": query_id,
                "year": year,

                "field_id": field_id,
                "field_name": field_name,

                "count": int(group["count"]),

                "query_type": query_type,

                "status": status,

                "retrieved_at": RETRIEVAL_TIMESTAMP

            })

        result = {

            "query_id": query_id,
            "query_type": query_type,
            "model_id": model_id,
            "year": year,

            "search_expression": search_expression,

            "returned_total": returned_total,
            "grouped_total": grouped_total,

            "groups_count": groups_count,

            "timed_out": timed_out,
            "complete": complete,

            "status": status,

            "raw_files": raw_pages,

            "records": records

        }

        logging.info(
            f"{query_id}: {status}; "
            f"total={returned_total}; "
            f"grouped={grouped_total}"
        )

        return result

    except Exception as error:

        logging.exception(
            f"Query failed: {query_id}"
        )

        return {

            "query_id": query_id,
            "query_type": query_type,
            "model_id": model_id,
            "year": year,

            "search_expression": search_expression,

            "returned_total": None,
            "grouped_total": None,

            "complete": False,
            "status": "failed",

            "error": str(error),

            "records": [],
            "raw_files": raw_pages

        }


# ============================================================
# 6. BUILD QUERY SPECIFICATION
# ============================================================

query_specifications = []

for model_id, config in MODELS.items():

    for year in YEARS:

        query_specifications.append({

            "query_type": "model",
            "model_id": model_id,
            "query_id": config["query_id"],
            "year": year,
            "search": config["search"]

        })


for year in YEARS:

    query_specifications.append({

        "query_type": "baseline",
        "model_id": None,
        "query_id": "all_works_v1",
        "year": year,
        "search": None

    })


# Save exact specifications before execution.

specification = {

    "database": "OpenAlex",
    "endpoint": API_URL,

    "retrieval_timestamp": RETRIEVAL_TIMESTAMP,

    "start_year": START_YEAR,
    "end_year": END_YEAR,

    "models": MODELS,

    "eligibility_filters": ELIGIBILITY_FILTERS,

    "common_params": COMMON_PARAMS,

    "group_by": GROUP_BY,

    "expected_model_queries": len(MODELS) * len(YEARS),

    "expected_baseline_queries": len(YEARS),

    "expected_total_queries": len(query_specifications)

}

save_json(
    specification,
    OUTPUT_DIR / "query_specification.json"
)


# ============================================================
# 7. EXECUTE ALL QUERIES
# ============================================================

results = []

for specification_item in tqdm(
    query_specifications,
    desc="OpenAlex retrieval"
):

    result = retrieve_grouped_counts(

        query_id=make_query_id(
            specification_item["query_type"],
            specification_item["model_id"] or "all",
            specification_item["year"]
        ),

        year=specification_item["year"],

        model_id=specification_item["model_id"],

        search_expression=specification_item["search"]

    )

    results.append(result)

    time.sleep(REQUEST_DELAY)


# ============================================================
# 8. SAVE QUERY-LEVEL VALIDATION
# ============================================================

query_audit = []

for result in results:

    query_audit.append({

        "query_id": result["query_id"],

        "query_type": result["query_type"],

        "model_id": result["model_id"],

        "year": result["year"],

        "search_expression": result["search_expression"],

        "returned_total": result["returned_total"],

        "grouped_total": result["grouped_total"],

        "groups_count": result["groups_count"],

        "complete": result["complete"],

        "status": result["status"],

        "error": result.get("error"),

        "raw_files": json.dumps(result["raw_files"])

    })

audit_df = pd.DataFrame(query_audit)

audit_df.to_csv(
    OUTPUT_DIR / "query_audit.csv",
    index=False
)


# ============================================================
# 9. CONVERT TO LONG-FORM DATA
# ============================================================

records = []

for result in results:
    records.extend(result["records"])

counts_df = pd.DataFrame(records)

if not counts_df.empty:

    counts_df.to_csv(
        OUTPUT_DIR / "raw_grouped_counts.csv",
        index=False
    )


# ============================================================
# 10. MERGE MODEL COUNTS WITH BASELINE COUNTS
# ============================================================

if not counts_df.empty:

    model_counts = counts_df[
        counts_df["query_type"] == "model"
    ].copy()

    baseline_counts = counts_df[
        counts_df["query_type"] == "baseline"
    ].copy()

    baseline_counts = baseline_counts.rename(
        columns={
            "count": "field_total",
            "status": "baseline_status"
        }
    )

    baseline_counts = baseline_counts[
        [
            "year",
            "field_id",
            "field_name",
            "field_total",
            "baseline_status"
        ]
    ]

    # Build a field universe separately for each year.
    # This preserves unknown/unclassified works.

    field_universe = pd.concat(
        [
            model_counts[["year", "field_id", "field_name"]],
            baseline_counts[["year", "field_id", "field_name"]]
        ],
        ignore_index=True
    ).drop_duplicates(
        subset=["year", "field_id"]
    )

    # Cross model/year/field combinations.
    # A zero is assigned ONLY when the corresponding
    # model query and baseline query both succeeded.

    model_years = model_counts[
        ["model_id", "query_id", "year"]
    ].drop_duplicates()

    complete_grid = model_years.merge(
        field_universe,
        on="year",
        how="outer"
    )

    final_df = complete_grid.merge(
        model_counts[
            [
                "model_id",
                "query_id",
                "year",
                "field_id",
                "count",
                "status",
                "retrieved_at"
            ]
        ],
        on=[
            "model_id",
            "query_id",
            "year",
            "field_id"
        ],
        how="left"
    )

    final_df = final_df.merge(
        baseline_counts,
        on=["year", "field_id"],
        how="left"
    )

    final_df = final_df.rename(
        columns={
            "count": "model_count",
            "status": "status"
        }
    )

    # Determine whether missing model groups are genuine zeros.

    successful_model_queries = set(
        zip(
            audit_df.loc[
                (audit_df["query_type"] == "model")
                & (audit_df["status"] == "successful"),
                "model_id"
            ],
            audit_df.loc[
                (audit_df["query_type"] == "model")
                & (audit_df["status"] == "successful"),
                "year"
            ]
        )
    )

    successful_baseline_years = set(
        audit_df.loc[
            (audit_df["query_type"] == "baseline")
            & (audit_df["status"] == "successful"),
            "year"
        ]
    )

    def assign_missing_count(row):

        if pd.notna(row["model_count"]):
            return row["model_count"]

        if (
            (row["model_id"], row["year"])
            in successful_model_queries
            and row["year"] in successful_baseline_years
        ):
            return 0

        return pd.NA

    final_df["model_count"] = final_df.apply(
        assign_missing_count,
        axis=1
    )

    final_df["source"] = "OpenAlex"

    # Final column order

    final_df = final_df[
        [
            "model_id",
            "query_id",
            "year",
            "field_id",
            "field_name",
            "model_count",
            "field_total",
            "retrieved_at",
            "source",
            "status",
            "baseline_status"
        ]
    ]

    final_df.to_csv(
        OUTPUT_DIR / "model_field_year_counts.csv",
        index=False
    )


# ============================================================
# 11. SUMMARY AND FINAL VALIDATION
# ============================================================

summary = {

    "expected_queries": len(query_specifications),

    "successful_queries": int(
        (audit_df["status"] == "successful").sum()
    ),

    "incomplete_queries": int(
        audit_df["status"].str.startswith("incomplete").sum()
    ),

    "failed_queries": int(
        (audit_df["status"] == "failed").sum()
    ),

    "retrieved_at": RETRIEVAL_TIMESTAMP

}

save_json(
    summary,
    OUTPUT_DIR / "retrieval_summary.json"
)

print("\nRETRIEVAL FINISHED")

print(json.dumps(summary, indent=2))

print("\nOutput directory:")
print(OUTPUT_DIR.resolve())
