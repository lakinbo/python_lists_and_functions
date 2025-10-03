import random

fav_movies = ["Movie 1", "Movie 2", "Movie 3", "Movie 4", "Movie 5"]
random_nums = [23, 12, 11, 76,43]
user_input = []

print(fav_movies)
print(random_nums)
print(user_input)

print("First movie on my list",fav_movies[0])
print("Last movie on my list ", fav_movies[-1])

random_nums[2] = 30
print("After change", random_nums)

fav_movies.append("Movie 6")
fav_movies.append("Movie 7")

print("After append: ", fav_movies)
print("Total number of movies in my list: ", len(fav_movies))
fav_movies.remove("Movie 3")
print("After remove: ", fav_movies)

num = 113
# if num in random_nums:
#     print(f"Is {num} in the list of numbers? {True}")
# else:
#     print(f"Is {num} in the list of numbers? {False}")

print(f"Is {num} in the list of numbers? {num in random_nums}")

# numbers: 0, 1, 2, 3, 4, 5
for number in range(5):
    print(number)

fruits = ["Apple", "Orange", "Kiwi"]
for fruit in fruits:
    print("The fruit is: ", fruit)

numbers = [1, 2, 3, 4]
for num in numbers:
    print(f"The square of {num} is {num*num}")

