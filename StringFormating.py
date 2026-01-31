w="Welcome {} to {} Wscubetech".format("hello",20)
print(w)


w="Welcome {1} to {0} Wscubetech".format("hello",20)
print(w)

w="Welcome {b:^10} to {a} Wscubetech".format(a=30,b=40)     # b:10 :10 ye space declare kar raha hai 
print(w)                                               # --------10
                                                       # ^ ----10----     < 10--------    > --------10
                                                       