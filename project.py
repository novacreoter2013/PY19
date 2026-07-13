def square_it_out(start, end):
    even_squares = []
    odd_squares = []
    
    current = start
    while current <= end:
        square = current * current
        
        if square % 2 == 0:
            even_squares.append(square)
        else:
            odd_squares.append(square)
            
        current = current + 1
            
    print("Even squares:", even_squares)
    print("Odd squares:", odd_squares)

start_range = int(input("Enter starting number: "))
end_range = int(input("Enter ending number: "))

square_it_out(start_range, end_range)