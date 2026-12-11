staff_password = "cinema123"
# movie_salons = {
#     "Salon 1": {"capacity": 100},
#     "Salon 2": {"capacity": 50},
#     "Salon 3": {"capacity": 75}
#}
movies = {
    "The Matrix": {"genre": ("Sci-Fi", "Action"), "price": 12.00,  "showtimes": [{"option": 1, "start_time": "18:00", "salon": "Salon 1", "remaining_seats": 50}, {"option": 2, "start_time": "21:00", "salon": "Salon 2", "remaining_seats": 50}]},
    "Inception": {"genre": ("Sci-Fi", "Thriller"), "price": 14.00, "showtimes": [{"option": 1, "start_time": "19:00", "salon": "Salon 1", "remaining_seats": 100}, {"option": 2, "start_time": "22:00", "salon": "Salon 1", "remaining_seats": 100}]},
    "The Godfather": {"genre": ("Crime", "Drama"), "price": 13.00, "showtimes": [{"option": 1, "start_time": "20:00", "salon": "Salon 3", "remaining_seats": 75}, {"option": 2, "start_time": "23:00", "salon": "Salon 3", "remaining_seats": 75}]}
}
tickets_sold = {
    "The Matrix": [0,0],
    "Inception" : [0,0],
    "The Godfather" : [0,0]
}
snack_bar_menu = {
    "Popcorn (Small)": 5.00,
    "Popcorn (Large)": 6.00,
    "Cola": 3.50,
    "Water": 2.00,
    "Candy": 4.00
}
ticket_bookings = {} #customer's current (not yet paid) order is stored here
customer_history = {} #paid orders are stored here, a list of orders for each customer

def add_movie(title, genre, price, showtimes): #staff can add new movies to the system
    movies[title] = {"genre": genre, "price": price, "showtimes": showtimes}
    #tickets_sold[title] = (0,0)
    tickets_sold[title] = [0] * len(showtimes)
    print(f"Movie '{title}' added successfully.")
def find_showtime(movie_title, showtime_option): 
    for item in movies[movie_title]["showtimes"]:
        if item["option"] == showtime_option:
            return item
    return None
def list_all_movies():
    print("Currently showing movies:")
    for title, details in movies.items():
        print(f"Title: {title}, Genre: {details['genre']}, Price: ${details['price']:.2f}")
        for showtime in details['showtimes']:
            print(f"Option: {showtime['option']} - Showtime: {showtime['start_time']} in {showtime['salon']}")
def list_movies_by_genre(genre):
    found = False
    for title, details in movies.items():
        movie_genres = [g.lower() for g in details["genre"]]
        if genre.strip().lower() in movie_genres:
            found = True
            print(f"Title: {title}, Price: ${details['price']:.2f}")
            for showtime in details['showtimes']:
                print(f"Option: {showtime['option']}, Showtime: {showtime['start_time']} in {showtime['salon']}")
    if not found:
        print(f"Sorry, no movies found for genre: {genre}.")
def list_genres():
    all_genres = set() #a set keeps every genre only once
    for details in movies.values():
        all_genres.update(details["genre"])
    print("Available genres: " + ", ".join(sorted(all_genres)))
def book_tickets(movie_title, showtime_option, num_seats, customer_name): #returns true if the booking worked
    if movie_title not in movies:
        print(f"Sorry, movie '{movie_title}' not found.")
        return False
    showtime = find_showtime(movie_title, showtime_option)
    if showtime is None:
        print(f"Sorry, showtime option '{showtime_option}' not found for movie '{movie_title}'.")
        return False
    if num_seats <= 0:
        print("Number of seats must be at least 1.")
        return False
    if num_seats > showtime["remaining_seats"]:
        print(f"Sorry, only {showtime['remaining_seats']} seats are available for this showtime.")
        return False
    ticket_bookings[customer_name] = {
        "movie": movie_title,
        "showtime": showtime_option,
        "seats": num_seats,
        "snacks": []
    }
    print(f"{num_seats} seat(s) reserved for '{movie_title}' at showtime option {showtime_option}. They will be confirmed at checkout.")

    return True
def list_snack():
    print("Available snacks:")
    for item, price in snack_bar_menu.items():
        print(f"{item}: ${price:.2f}")
def order_snack(item, quantity, customer_name):
    if customer_name not in ticket_bookings:
        print("Please book tickets before ordering snacks.")
        return
    if item not in snack_bar_menu:
        print(f"Sorry, '{item}' is not available.")
        return
    if quantity <= 0:
        print("Quantity must be at least 1.")
        return
    total_cost = snack_bar_menu[item] * quantity
    ticket_bookings[customer_name]["snacks"].append({"item": item, "quantity": quantity, "total_cost": total_cost})
def print_ticket(customer_name): #checkout: prints the receipt, updates seats and saves the order
    if customer_name not in ticket_bookings:
        print(f"No movie selected for {customer_name}. Please book tickets before checking out.")
        return
    booking = ticket_bookings[customer_name]
    showtime = find_showtime(booking["movie"], booking["showtime"])
    if booking["seats"] > showtime["remaining_seats"]: #seats may have been sold since the booking
        print(f"Sorry, only {showtime['remaining_seats']} seats are left now. The order was cancelled.")
        del ticket_bookings[customer_name]
        return
    ticket_price = movies[booking['movie']]['price'] * booking['seats']
    snack_total = sum(snack["total_cost"] for snack in booking["snacks"]) #bu kodu anlamadım tekrar bakılacak
    subtotal = ticket_price + snack_total
    fee_rates = (1.05, 1.02, 1.01)
    total_with_fees = calculate_ticket(subtotal, fee_rates)
    print(f"========== RECEIPT ==========")
    print(f"Customer: {customer_name}")
    print(f"Movie: {booking['movie']} (Showtime Option: {booking['showtime']["start_time"]})")
    print(f"------------------------------")
    print(f"Tickets: ({booking['seats']} x ${movies[booking['movie']]['price']:.2f})   ${ticket_price:.2f}")
    for snack in booking["snacks"]:
        print(f"{snack['item']} x{snack['quantity']}   ${snack['total_cost']:.2f}")
    print(f"------------------------------")
    print(f"Subtotal:               ${subtotal:.2f}")
    print(f"Total with fees:         ${total_with_fees:.2f}")
    showtime["remaining_seats"] -= booking["seats"] #seats are taken only after checkout
    tickets_sold[booking["movie"]][booking["showtime"] - 1] += booking["seats"] #for the popularity report
    booking["total"] = total_with_fees
    if customer_name not in customer_history:
        customer_history[customer_name] = []
    customer_history[customer_name].append(booking) #old orders are kept, not overwritten
    del ticket_bookings[customer_name]
#def calculate_ticket(current_total, fee_rates):
    # if not fee_rates:
    #     return current_total
    # return calculate_ticket(
    #     current_total * (1 + fee_rates[0]),
    #     fee_rates[1:]
    # )
def calculate_ticket(total, fee_rates, fee_index=0):
    if fee_index == len(fee_rates):
        return total

    total_after_fee = total * fee_rates[fee_index]
    return calculate_ticket(total_after_fee, fee_rates, fee_index + 1)
def list_movies_by_price():
    cevap = input("How would you like to list? Highest(0) - Lowest(1) or would you like to filter a price? (2)")
    movies_price = {}
    for title, details in movies.items():
        movies_price[title] = details["price"]

    if cevap == "0":
        sorted_movies = sorted(
            movies_price.items(),
            key=lambda movie: movie[1],
            reverse=True
        )
    elif cevap == "1":
        sorted_movies = sorted(
            movies_price.items(),
            key=lambda movie: movie[1]
        )
    elif cevap == "2":
        max_p = float(input("What is the max price? "))
        sorted_movies = list(filter(lambda movie: movie[1] <= max_p, movies_price.items())) # movie[0]= movie_name, movie[1] = price 
        if sorted_movies is None:
            print("No movies found for this choice.")
    else:
        print("Invalid choice. Enter 0, 1 or 2.")
        return



    for title, price in sorted_movies:
        print(f"Title: {title}, Price: ${price:.2f}")
def booking_flow(customer_name): #book tickets -> order snacks -> checkout
    movie_title = input("Enter the movie title you want to book tickets for: ").strip()
    showtime_option =int(input("Enter the showtime option number: "))
    num_seats = int(input("Enter the number of seats you want to book: "))
    if not book_tickets(movie_title, showtime_option, num_seats, customer_name):
        return
    snack_choice = input("Would you like to order snacks? (yes/no): ").strip().lower()
    if snack_choice == "yes":
        list_snack()
        snack_orders = input("Enter the snacks you want to order (comma-separated): ").split(",")
        for snack in snack_orders:
            snack = snack.strip() 
            if snack == "":
                continue
            if snack not in snack_bar_menu:
                print(f"Sorry, '{snack}' is not available.")
                continue
            quantity = int(input(f"How many '{snack}'? "))
            order_snack(snack, quantity, customer_name)
    print_ticket(customer_name)
def measure_popularity():
    toplam = {}

    for movie, showtime_sales in tickets_sold.items():
        toplam[movie] = sum(showtime_sales)

    if not toplam or max(toplam.values()) == 0:
        print("No tickets have been sold yet.")
        return

    toplam_sorted = sorted(
        toplam.items(),key=lambda movie: movie[1],reverse=True
    )

    movie, tickets = toplam_sorted[0]
    print(f"The most popular movie is {movie} with {tickets} tickets sold.")
def find_by_customer_name(customer_name):
    for name, details in customer_history.items():
        if customer_name == name:
            print(f"Order {order_number}")
            print(f"Movie: {details['movie']}")
            print(f"Showtime option: {details['showtime']}")
            print(f"Seats: {details['seats']}")
            print(f"Total: ${details['total']:.2f}")
        else:
            print("Wrong name or no customer.")
while True:
    answer = input("Are you a staff member or a customer? (staff/customer/exit): ").strip().lower()
    if answer == "exit":
        print("Goodbye.")
        break
    elif answer == "staff":
        password = input("Please enter the staff password: ")
        if password != staff_password:
            print("Invalid password.")
        else:
            print("Password accepted")
            choice_staff = int(input("Manage movies (0) or view all customer booking histories (1), or view a customers booking (2): "))
            if choice_staff == 0:
                choice = input("Do you want to add a new movie? (yes/no): ").strip().lower()
                if choice == "yes":
                    title = input("Enter movie title: ").strip()
                    genre_input = input("Enter movie genres (comma-separated): ")
                    genre = []
                    for g in genre_input.split(","):
                        g = g.strip()
                        if g != "" and g not in genre: #the same genre can't be added twice!
                            genre.append(g)
                    genre = tuple(genre)
                    price = float(input("Enter ticket price: "))
                    showtimes = []
                    while True:
                        start_time = input("Enter the shows starttime : ").strip()
                        salon = input("Enter salon for this showtime: ")
                        seats = int(input("Enter number of seats for this showtime: "))
                        showtimes.append({"option": len(showtimes) + 1, "start_time": start_time, "salon": salon, "remaining_seats": seats})
                        add_movie(title, genre, price, showtimes)
                else:
                    print("No new movie added. Bye.")
            elif choice_staff == 1:
                if not customer_history:
                    print("No customer orders have been completed yet.")
                else:
                    for customer_name, orders in customer_history.items():
                        print(f"\nCustomer Name: {customer_name}")
                        for order_number, order in enumerate(orders, start=1):
                            print(f"  Order {order_number}")
                            print(f"    Movie: {order['movie']}")
                            print(f"    Showtime option: {order['showtime']}")
                            print(f"    Seats: {order['seats']}")
                            for snack in order["snacks"]:
                                print(f"    {snack['item']} x{snack['quantity']} ${snack['total_cost']:.2f}")
                            print(f"    Total: ${order['total']:.2f}")
            elif choice_staff == 2:
                cs_name = input("What is the customers name: ")
                find_by_customer_name()
            else:
                print("Invalid choice. Enter 0 or 1.")
    elif answer == "customer":
        customer_name = input("Please enter your name: ")
        print(f"Welcome, {customer_name}! You can view movies and book tickets.")
        choice_customer = input("Press 1 to view all movies, or 2 to search by genre, 3 to search by price, 4 to see todays most popular movie: ")
        if choice_customer == "1":
            list_all_movies()
            want_to_book = input("Would you like to book tickets for a movie? (yes/no): ").strip().lower()
            if want_to_book == "yes":
                booking_flow(customer_name)
        elif choice_customer == "2":
            list_genres()
            genre_choice = input("Enter genre to search for: ")
            list_movies_by_genre(genre_choice)
            answer_book = input("Would you like to book tickets for a movie? (yes/no): ").strip().lower()
            if answer_book == "yes":
                list_all_movies()
                booking_flow(customer_name)
        elif choice_customer == "3":
            list_movies_by_price()
            price_choice = input("Would you like to buy a ticket? (yes/no): ").strip().lower()
            if price_choice == "yes":
                booking_flow(customer_name)
            else:
                print("OK, bye.")
        elif choice_customer == "4":
            measure_popularity()
            populair_choice = input("Would you like to buy a ticket? (yes/no): ").strip().lower()
            if populair_choice == "yes":
                list_all_movies()
                booking_flow(customer_name)
        
        else:
            print("Invalid choice. Enter 1, 2 or 3.")
    else:
        print("Please type 'staff', 'customer' or 'exit'.")
