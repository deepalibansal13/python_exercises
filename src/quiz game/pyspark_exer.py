from pyspark.sql import SparkSession



spark = SparkSession.builder.appName("Basic").getOrCreate()
df = spark.read.csv("C:\pythinexamples\fur_colors.csv")
df.printSchema()
df.show()