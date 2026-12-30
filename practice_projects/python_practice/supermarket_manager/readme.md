I have to prepare for a data engineer technical interview. I received the following details from the recruiter regarding the interview

Duration: 45 Minutes via HackerRank.
The Task: You will review an ETL pipeline "Merge Request" riddled with various bugs, logic errors, and architectural flaws.
Your Role: Act as the lead reviewer. You’ll walk us through the code, leave comments, and discuss how you would refactor the pipeline for production.
Agenda

Quick Tips

Think Out Loud: We value your rationale and decision-making process.
Prioritize: Focus on high-impact structural and logic flaws before minor formatting "nitpicks."
Think About: Logic & Reliability, System Design and Maintainability

I know the company predominantly uses the following tech Highly proficient in tools and languages such as- Python, PySpark, Airflow, Hadoop, Spark, Kafka, SQL, Git. 

Please can you give me examples to help me prepare

Bugs to look out for

1. Using df.collect() on all rows
    a. This brings all rows into a single list on your local machine from the distributed spark dataframe. 
    b. Very inefficient with large datasets as uses large amount of memory
    c. Will potentially crash 
    d. Defeats the purpose of using spark

2. No logger info which shows row count after filtering and dropping records
    a. Don't see data drift

3. Not using try/esle and correct error handling

4. Hardcoded passwords

5. Use df.cache() or df.persist() to store dataframe in memory as otherwise spark runs entire chain of transformations every time you run an action

