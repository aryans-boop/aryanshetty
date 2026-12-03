def summarise (*scores, **meta):
    avg=sum(scores)/len(scores)
    return {'average':avg, "details":meta}
print(summarise(80,90,100, subject="meta", term=1))
    