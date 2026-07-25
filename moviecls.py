class Movie:
    def __init__(self, name, director, rating):
        self.name=name
        self.director=director
        self.rating=rating
    def display(self):
        print( self.name, self.director, self.rating)

name=input("Enter the movie name:")
director=input("Enter the director name:")
rating=float(input("Enter the ratings:"))
m1=Movie(name, director, rating)


name=input("Enter the movie name:")
director=input("Enter the director name:")
rating=float(input("Enter the ratings:"))
m2=Movie(name, director, rating)


m1.display()
m2.display()
