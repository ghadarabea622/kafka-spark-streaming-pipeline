from pyspark.sql import SparkSession
from pyspark.sql.functions import from_json, col
from pyspark.sql.types import StructType, StructField, StringType, DoubleType, LongType, IntegerType

# إنشاء Spark session
spark = SparkSession.builder \
    .appName("Kafka to HDFS Streaming") \
    .getOrCreate()

# schema
schema = StructType([
    StructField("id", IntegerType()),
    StructField("amount", DoubleType()),
    StructField("currency", StringType()),
    StructField("timestamp", LongType())
])

# قراءة من Kafka
df = spark.readStream \
    .format("kafka") \
    .option("kafka.bootstrap.servers", "broker:29092") \
    .option("subscribe", "transactions") \
    .load()

# تحويل + parsing JSON
json_df = df.selectExpr("CAST(value AS STRING) as json_value") \
    .select(from_json(col("json_value"), schema).alias("data")) \
    .select("data.*")

# الكتابة إلى HDFS (Parquet)
query = json_df.writeStream \
    .format("parquet") \
    .outputMode("append") \
    .option("path", "hdfs://namenode:9000/data/raw/transactions_parquet") \
    .option("checkpointLocation", "hdfs://namenode:9000/data/checkpoints/streaming_checkpoints") \
    .start()

query.awaitTermination()
    