from Airchive import vector_db

def retrieve_with_scores(vector_db=vector_db,query="Hello, how are you?",k=5):
    results=vector_db.similarity_search_with_score(query,k=k)
    return results
def normalize_scores(results,score_types="distance"):
    normalized=[]
    for doc,score in results:
        if score_types=="distance":
            similarity=1/(1+score)
        else:
            similarity=score
        normalized.append((doc,similarity))
    return normalized
def compute_confidence(normalized):
    similarities=[sim for _,sim in normalized]

    if not similarities:
        return {
            "best":0.0,
            "strong_count":0.0,
            "gap":0.0
        }
    similarities.sort(reverse=True)

    best=similarities[0]
    second=similarities[1] if len(similarities)>1 else 0.0
    gap=best-second
    strong_count=sum(sim>0.55 for sim in similarities)
    return {
        "best":best,
        "strong_count":strong_count,
        "gap":gap
    }

def expand_or_not(confidence):
    best=confidence["best"]
    strong_count=confidence["strong_count"]
    gap=confidence["gap"]

    if best<0.55:
        return True
    if strong_count<2:
        return True
    if gap>0.25:
        return True
    
    return False

def paper_retrieve(vector_db,query,score_type="distance"):
    raw_results=retrieve_with_scores(vector_db=vector_db,query=query,k=5)
    normalized=normalize_scores(results=raw_results)
    confidence=compute_confidence(normalized=normalized)

    expand=expand_or_not(confidence=confidence)

    return {
        "expand":expand,
        "confidence":confidence,
        "documents":[doc for doc,_ in normalized]
    }

if __name__=="__main__":
    query="Is quantum synchronisation sufficient to explain energy transfer?"
    results=paper_retrieve(vector_db,query)
    if results["expand"]:
        print("The knowledge database needs to be expanded!")
    else:
        print("The knowledge is sufficient!")
    print(results["confidence"])
    for doc in results["documents"]:
        print(doc.page_content)



