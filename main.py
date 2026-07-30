from langchain_huggingface import HuggingFaceEmbeddings
from langchain_openrouter import ChatOpenRouter
from dotenv import load_dotenv
from sql_functions import get_table_names,describe_table,execute_query
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np 
load_dotenv()
User_queary = input("write your input: ")
# User_queary = "list the name of the customer who have TotalAmount > 2300"
print(User_queary)
tables= get_table_names("Test_db")
table_data = {}
for table in tables:
    data=describe_table("Test_db",table)
    table_data[table]=data
embeddings =  HuggingFaceEmbeddings( model_name ="sentence-transformers/all-MiniLM-L6-v2" )
vector_tbl = embeddings.embed_documents(table_data.values())
vector_qry = embeddings.embed_query(User_queary)

scores = cosine_similarity([vector_qry],vector_tbl)[0]
# print(sorted(list(enumerate(scores)),key = lambda x:x[1]))
sorted_scores = sorted(enumerate(scores), key=lambda item: item[1], reverse=True)

#most relivant
index1 , _ = sorted_scores[0]
#2nd most relivant 
index2 , _ =sorted_scores[1]

most_relivant_tables = [tables[index1],tables[index2]]
table_desc=""
for table in most_relivant_tables:
    table_desc+=table
    table_desc+=describe_table("Test_db",table)
    table_desc += "\n"
model = ChatOpenRouter(
    model="nvidia/nemotron-3-ultra-550b-a55b:free",
    temperature=0.3,
)

# Example usage
response = model.invoke(f"You are an Sql expert these are the schemas of the 2 tables {table_desc} your job is to generate an sql queary for the following queary {User_queary} do not generate anything else")
print(execute_query("Test_db",response.content.replace("\n"," ")))