def build_competitor_queries(
        competitors:list[str]
) -> list[str]:

#Reusable helper functions for competitor research.

    queries=[]
    for competitor in competitors:
        query=(
            f"{competitor} digital banking platform "
            "products target customers capabilities"
            "strengths and recent developments"
        )

        queries.append(query)
    return queries