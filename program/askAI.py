#-*_ coding:utf-8 -*-
'''
大搬运 2.1.0 配套
2025/8/10
支持转发AI评论，AI模型使用火山方舟的doubao-seed-1-6-250615，
也就是豆包

'''
from volcenginesdkarkruntime import Ark

base_url="https://ark.cn-beijing.volces.com/api/v3"
api_key="c08e8dba-8a32-43de-b858-da968c665fd6"
ai_model="doubao-seed-1-6-250615"

def askAI(question):
	client = Ark(base_url=base_url, api_key=api_key)
	response = client.chat.completions.create(
		model=ai_model,
		messages=[
			{
				"role": "user",
				"content": [
					{"type": "text", "text": question},
				],
			}
		],
		extra_headers={'x-is-encrypted': 'true'},
	)
	
	return response.choices[0].message.content
	
if __name__ == "__main__":
	print(askAI("你好，AI"))
