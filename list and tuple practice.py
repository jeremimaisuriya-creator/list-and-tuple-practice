#write to ask the user to enter name of their 3 favorite movie & store them in a list

movie=[]
movie1=input("enter the movie name:-")
movie2=input("enter the movie name:-")
movie3=input("enter the movie name:-")

movie.append(movie1)
movie.append(movie2)
movie.append(movie3)
print(movie)

#wap to check if a list contains a palindrome of element

list1=[1,2,1]
list2=[1,2,3]

copy_list1=list1.copy()
copy_list1.reverse()

if(copy_list1==list1):
    print("palindrom")
else:
    print(" no palindrom")


    #wap to count the number of student with the A  GRADE in folling tuple list

    Grade=("C","D","A","A","B","B","A")
    print(Grade.count("A"))


Grade=("C","D","A","A","B","B","A")
print(Grade.count("A"))
print(Grade)