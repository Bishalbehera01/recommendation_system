def hybrid_recommend(title, df, cosine_sim, top_n=10):

    if title not in df['title'].values:
        return []

    idx = df[df['title'] == title].index[0]

    sim_scores = list(enumerate(cosine_sim[idx]))

    results = []

    for i, sim in sim_scores:
        hybrid_score = 0.7 * sim + 0.3 * df.iloc[i]['pop_score']
        results.append((i, hybrid_score))

    results = sorted(results, key=lambda x: x[1], reverse=True)[1:top_n+1]

    movie_indices = [i[0] for i in results]

    return df.iloc[movie_indices][['title', 'vote_average']]