# Maak met behulp van onderstaande lijsten een dictionary van lijsten.

films = [ "The Holy Grail",
          "Life of Brian",
          "Meaning of Life",
          "Completely Different"]

scores = [
    [ 9, 10, 9.5, 8.5, 3, 7.5 ,8 ], # Grail
    [ 10, 10, 0, 9, 1, 8, 7.5, 8 ], # Brian
    [ 7, 6, 5 ],                    # Life
    [ 6, 5, 6, 6 ]                  # Different
] 


filmscores = {}

for index,film in enumerate(films):
   
        sleutel = film
        waarde = scores[index]

        filmscores[sleutel] = waarde
        

for film,score in filmscores.items():
        gem = sum(score) /len(score)
        print(film ,':', round(gem,1))
