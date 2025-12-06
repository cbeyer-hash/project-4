import heapq

queue_prioritiy=[] #this is for min heaps
number_of_requests=0 #goes up for every plane request

#these are for messages that need to be sent out

def make_new_request(priority, info):
    flight=info["flight_number"]
    ftype=info["flight_type"]
    starting_point=info["start"]
    ending_point=info["end"]

    if priority ==1:
        print(f"\n EMERGENCY! EMERGENCY I SAY! Flight {flight} NEEDS TO {ftype} RIGHT NOW!!!")
        print(f"     from {starting_point} to {ending_point}")
    elif priority ==2:
        print(f"\n urgent message: flight {flight} needs to be handled at all cost")
        print(f"  {ftype.capitalize} from {starting_point} to {ending_point}")
    else:
        print(f"\n flight {flight} has been added to the queue")
        print(f"    {ftype.capitalize} from {starting_point} to {ending_point}")

def print_dispatch_memo(priority, info):
    flight=info["flight_number"]
    ftype=info["flight_type"]
    starting_point=info["start"]
    ending_point=info["end"]

    if priority ==1:
        print("ok...you did it, nobody died")
        print(f" flight {flight} has sucessfully completed its {ftype}")
        print(f" from: {starting_point} to {ending_point}")
    if priority ==2:
        print(f"\n flight {flight} has been processed and done with")
        print(f" {ftype} from {starting_point} to {ending_point} finished")
    else:
        print(f"\n flight {flight} has been dispatched, hang on")
        print(f" {ftype} from {starting_point} to {ending_point} finished")
def new_plane():
    global number_of_requests

    try:
        priority=int(input("enter priority number: (1-10) "))
        if priority < 1 or priority > 10: #so it cannot be anything under 1 or over 10
            print("priority number is invalid.")
            return
    except: #if letters are put in
        print("invalid input")
        return
    flight_number=input("enter flight number: ")
    flight_type=input("enter flight type: ")

    origin=input("start:")
    destination=input("end:")

    number_of_requests+=1 #adds to requests

    flight_information={#prints all the info
        "flight_number":flight_number,
        "flight_type":flight_type,
        "start":origin,
        "end":destination,
    }

    #now ya gotta push it into the min heap
    heapq.heappush(queue_prioritiy, (priority, number_of_requests, flight_information))
    #now print da special messagegdygesauycvsyucu
    make_new_request(priority,flight_information)

def view_next():
    if not queue_prioritiy:
        print("no planes are waiting... THEY STOLE OUR PLANES!")
        return

    priority, order, info=queue_prioritiy[0]

    print("\nNext plane has been scheduled:")
    print(f"   Flight: {info['flight_number']}")
    print(f"   Type:   {info['flight_type']}")
    print(f"   From:   {info['start']}")
    print(f"   To:     {info['end']}")
    print(f"   Priority: {priority}")
    print(f"   Request Order: {order}\n")
def dispatch():
    if not queue_prioritiy:
        print("no planes to dispatch right now... good job")
        return

        priority, order, info=heapq.heappop(queue_prioritiy)

        print_dispatch_memo(priority, info)

        #next we show off all planes
def show_all():
    if not queue_prioritiy:
        print("no planes are currently waiting for you.")
        return
    print("planes are currently waiting for you.")
    for priority, order, info in queue_prioritiy:
        print(f" - {info['flight_number']} | priority {priority} | order {order} | {info['flight_type']} | {info['start']} | {info['end']}") #so all atributes are displayed, GOD THIS IS LONG
    print()

    #now to add the main menu

def main():
    while True:
        print(" AIRPORT RUNWAY SCHEDULER: welcome, sorry for screaming")
        print("1. Create new request")
        print("2. View next plane scheduled")
        print("3. Dispatch")
        print("4. Show all plane requests waiting for you")
        print("5. LEAVE")

        choice=input("enter your choice: (1-5): ")

        if choice=="1":
            new_plane()
        elif choice=="2":
            view_next()
        elif choice=="3":
            dispatch()
        elif choice=="4":
            show_all()
        else:
            print("invalid input")
if __name__ == "__main__":
    main()