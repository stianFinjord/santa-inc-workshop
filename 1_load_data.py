# Databricks notebook source
# MAGIC %md
# MAGIC # Steg 1: Last inn Julenissens data
# MAGIC
# MAGIC Kjør denne notebooken **én gang**: klikk **Run all** øverst. Det tar et par minutter.
# MAGIC
# MAGIC Den lager et sted til dataene (et *volume*) og kopierer alle rådatafilene fra dette repoet dit.
# MAGIC Når den skriver **Ferdig!**, går dere tilbake til README, lager deres egen notebook og åpner `2_TASKS.md`.

# COMMAND ----------

import os
import shutil

CATALOG = spark.sql("SELECT current_catalog()").first()[0]  # vanligvis "workspace" i Free Edition
SCHEMA = "santa"
VOLUME = "raw"

spark.sql(f"CREATE SCHEMA IF NOT EXISTS {CATALOG}.{SCHEMA}")
spark.sql(f"CREATE VOLUME IF NOT EXISTS {CATALOG}.{SCHEMA}.{VOLUME}")
target = f"/Volumes/{CATALOG}/{SCHEMA}/{VOLUME}"
print("Dataene havner i:", target)

# COMMAND ----------

# Finn data-mappen i dette repoet (den ligger ved siden av denne notebooken)
source = os.path.join(os.getcwd(), "data", "raw")
if not os.path.isdir(source):
    notebook_path = dbutils.notebook.entry_point.getDbutils().notebook().getContext().notebookPath().get()
    source = os.path.join("/Workspace" + os.path.dirname(notebook_path), "data", "raw")
assert os.path.isdir(source), f"Fant ikke data-mappen. Lette i: {source}"
print("Kopierer fra:", source)

# COMMAND ----------

copied = 0
for folder, _, files in os.walk(source):
    relative = os.path.relpath(folder, source)
    destination = target if relative == "." else os.path.join(target, relative)
    os.makedirs(destination, exist_ok=True)
    for name in files:
        shutil.copyfile(os.path.join(folder, name), os.path.join(destination, name))
        copied += 1
print(f"Kopierte {copied} filer")

# COMMAND ----------

# Sjekk hva som ligger i volumet nå
for item in sorted(os.listdir(target)):
    path = os.path.join(target, item)
    count = sum(len(f) for _, _, f in os.walk(path)) if os.path.isdir(path) else 1
    print(f"{item:<28} {count} fil(er)")

print(f"\nFerdig! Dataene ligger i: {target}/")
if CATALOG != "workspace":
    print(f"Merk: README og 2_TASKS.md sier /Volumes/workspace/santa/raw/. Dataene deres ligger i {target}/ i stedet.")
