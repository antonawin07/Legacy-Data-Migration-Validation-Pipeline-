import subprocess
import sys


# ============================================================
# RUN A PIPELINE STEP
# ============================================================

def run_step(script_name):

    print("\n" + "=" * 70)
    print(f"RUNNING: {script_name}")
    print("=" * 70)

    result = subprocess.run(
        [sys.executable, script_name]
    )

    if result.returncode != 0:

        print("\n" + "=" * 70)
        print(f"PIPELINE FAILED: {script_name}")
        print("=" * 70)

        sys.exit(1)

    print("\n" + "-" * 70)
    print(f"COMPLETED: {script_name}")
    print("-" * 70)


# ============================================================
# START PIPELINE
# ============================================================

print("=" * 70)
print("SQL DATA MIGRATION & VALIDATION PIPELINE")
print("=" * 70)


# ------------------------------------------------------------
# STEP 1: DATA PROFILING
# ------------------------------------------------------------

run_step("profile_data.py")


# ------------------------------------------------------------
# STEP 2: DATA CLEANING
# ------------------------------------------------------------

run_step("clean_data.py")


# ------------------------------------------------------------
# STEP 3: MYSQL MIGRATION
# ------------------------------------------------------------

run_step("migrate_to_mysql.py")


# ------------------------------------------------------------
# STEP 4: MIGRATION VALIDATION
# ------------------------------------------------------------

run_step("validate_migration.py")


# ============================================================
# PIPELINE COMPLETED
# ============================================================

print("\n" + "=" * 70)
print("✓ COMPLETE PIPELINE EXECUTED SUCCESSFULLY")
print("=" * 70)

print("\nPipeline stages completed:")
print("✓ Data profiling")
print("✓ Data cleaning")
print("✓ Rejected-record handling")
print("✓ MySQL migration")
print("✓ Source-to-target validation")
print("✓ Referential-integrity validation")