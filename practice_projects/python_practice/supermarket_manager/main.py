import enums as e
import logging
from pyspark.sql import SparkSession

spark = SparkSession.builder.getOrCreate()

logger = logging.getLogger(__name__)

df = spark.createDataFrame([
    ("Alice", 30),
    ("Bob", 25),
    ("Charlie", 35)
], ["name", "age"])

df.collect()

try:
    result = 10/0
except ZeroDivisionError:
    logger.error(f"You cannot divide by zero")
except Exception as err:
    print(type(err))
    print(err)
    logger.info(f'Failure of error type {err}')


#print(e.Category.FROZEN.vat_rate)
#print(e.Category.FRESH.aisle)