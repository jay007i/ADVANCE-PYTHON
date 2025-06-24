def outer():
    print("hello")
    def inner():  #nested loop
        print("welcome!")  
        def inner2():
            print("welcone again")
            def inner3():
                print("welcome again & again")
            inner3()
        inner2()      
    inner()
outer()
    #   using for code privacy 

    