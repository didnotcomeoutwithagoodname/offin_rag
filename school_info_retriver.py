import chromadb
from chromadb.config import Settings
import os
import chromadb
import pandas as pd
from chromadb.utils import embedding_functions
from chromadb.config import Settings
import chromadb
from chromadb.config import Settings
import os
import chromadb
# 然后重新初始化客户端
client = chromadb.PersistentClient(path='vector')
collection = client.get_or_create_collection(
    name="my_knowledge_base",
    #embedding_function=openai_ef  # 可选：不使用则移除此参数
)
collection.add(
    documents=['123'],
    metadatas=[{'1':1}],
    ids=['1']
)
# 设置环境变量避免某些冲突
os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"
os.environ["TOKENIZERS_PARALLELISM"] = "false"

def create_safe_client(db_path):
    """创建安全的ChromaDB客户端"""
    try:
        # 尝试不同的配置
        settings = Settings(
            chroma_db_impl="duckdb+parquet",
            persist_directory=db_path,
            anonymized_telemetry=False,
            allow_reset=True
        )
        
        client = chromadb.Client(settings)
        return client
    except:
        # 回退到最简单配置
        return chromadb.Client()

import os
import shutil
import chromadb
import pandas as pd
from chromadb.utils import embedding_functions

# 1. 初始化ChromaDB客户端（持久化模式）
import os
import shutil
import chromadb
# 然后重新初始化客户端
client = chromadb.PersistentClient(path='vector')
collection = client.get_or_create_collection(
    name="my_knowledge_base",
    #embedding_function=openai_ef  # 可选：不使用则移除此参数
)
collection.add(
    documents=['123'],
    metadatas=[{'1':1}],
    ids=['1']
)
#设置客户端地址
db_path = ".university_info"

# 然后重新初始化客户端
client = create_safe_client(db_path)

# 2. 创建集合
collection = client.get_or_create_collection(
    name="my_knowledge_base",
)

# 3. 准备你的DataFrame 
import csv
import pandas as pd
data = []
with open('school_data1.csv', encoding='utf-8') as file:
    csv_reader = csv.reader(file)
    for row in csv_reader:
        data.append(row)
df = pd.DataFrame(data, columns=data)  # 首行为列名


# 将DataFrame的每一行转换为文档，并添加到集合中
documents = []
metadatas = []
ids = []

for i in range(len(df.columns.tolist()[0][1::])):
    str = ''
    meta = {}
    for n in range(len(df.columns.tolist())):
        str+=df.columns.tolist()[n][0]+':'+df.columns.tolist()[n][i+1]+'\n'
        meta[df.columns.tolist()[n][0]] = df.columns.tolist()[n][i+1]
    documents.append(str)
    metadatas.append(meta)
    temp = f'{i}'
    ids.append(temp)

# 将数据批量添加到集合
collection.add(
    documents=documents,
    metadatas=metadatas,
    ids=ids
)

print("数据已成功存入ChromaDB知识库！")

# 5. 进行相似性查询验证
results = collection.query(
    query_texts=["ohio state university"],  # 用户问题
    n_results=1  # 返回最相关的1个结果
)

# 打印查询结果
print("最相关的答案：", results['documents'][0][0])