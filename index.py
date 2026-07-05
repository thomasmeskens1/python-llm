# pyrefly: ignore [missing-import]
from llm import linetojson
import json

'''First step: load a txt review file'''

file_list = []

with open("list.text", 'r', encoding="utf-8") as file:
    for line in file:
        file_list.append(line.strip())

'''Second and Third steps: conect with a local AI to analize the review, translate them to portuguese and save as JSON files in a list'''

json_list = []

for line in file_list:
    dict_review = json.loads(linetojson(line))
    json_list.append(dict_review)

'''Fourth Step enumerate positive, neutral and negatives reviews and merge them in a string file'''   
def countnmerge(dict_list):
    negativecounter = 0
    positivecounter = 0
    neutralcounter = 0
    strlistdict = []

    for review in json_list:
        if review["sentimento do review"] == "negativo":
            negativecounter += 1
        elif review["sentimento do review"] == "positivo":
            positivecounter += 1
        elif review["sentimento do review"] == "neutro":
            neutralcounter += 1
        strlistdict.append(str(review))

    unifiedtexts = "-".join(strlistdict)
    return unifiedtexts, negativecounter, positivecounter, neutralcounter
    
positive_reviews, negative_reviews, neutral_reviews, unitedreviews = countnmerge(json_list)
print(f"Total de reviews: {len(json_list)} sendo {positive_reviews} positivas, {negative_reviews} negativas e {neutral_reviews} neutras.\n")
print(f"\nReview unificado: {unitedreviews}")
