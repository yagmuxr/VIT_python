answer = input("What is your favorite 3 movies?")
answer= answer.split(", ")
for movie in answer:
    print(f"Your favorite movie is: {movie}")
print("First movie is: ", answer[0])
print("Last movie is: ", answer[-1])
print("Total number of movies: ", len(answer))
