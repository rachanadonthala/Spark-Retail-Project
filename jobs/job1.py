from pyspark.sql import SparkSession
spark=SparkSession.builder\
    .appName("RetailProject")\
    .getOrCreate()
sales_df= spark.read.csv("s3://yoraa/raw/retail_sales_dataset.csv",header=True,inferSchema=True)
sales_df.show(10)