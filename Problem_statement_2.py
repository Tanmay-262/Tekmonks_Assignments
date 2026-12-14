
class Vehicle:
    def __init__(self,plate,entry):
        self.plate=plate
        self.entry=entry
    def rate(self):
        return 0
class Bike(Vehicle):
    def rate(self):
        return 10
class Car(Vehicle):
    def rate(self):
        return 20
class Truck(Vehicle):
    def rate(self):
        return 50
class ParkingLot:
    def __init__(self,n):
        self.n=n
        self.slots={}
    def park(self,typ,plate,entry):
        for v in self.slots.values():
            if v.plate==plate:
                print("ALREADY PARKED")
                return
        if len(self.slots)>=self.n:
            print("LOTS FULL")
            return
        if typ=="BIKE":
            v=Bike(plate,entry)
        elif typ=="CAR":
            v=Car(plate,entry)
        elif typ=="TRUCK":
            v=Truck(plate,entry)
        else:
            print("INVALID VEHICLE")
            return
        for i in range(1,self.n+1):
            if i not in self.slots:
                self.slots[i]=v
                print("PARKED",plate,entry)
                return
    def exit(self,plate,exit_time):
        for slot,v in self.slots.items():
            if v.plate==plate:
                hours=(exit_time-v.entry)%24
                if hours==0:
                    hours=1
                fee=hours*v.rate()
                del self.slots[slot]
                print("EXIT",plate)
                print("FEE",fee)
                return
        print("VEHICLE NOT FOUND")
    def status(self):
        print("OCCUPIED:",len(self.slots))
        print("FREE:",self.n-len(self.slots))
n=int(input())
c=int(input())
p=ParkingLot(n)
for i in range(c):
    cmd=input().split()
    if cmd[0]=="PARK":
        p.park(cmd[1],cmd[2],int(cmd[3]))
    elif cmd[0]=="EXIT":
        p.exit(cmd[1],int(cmd[2]))
    elif cmd[0]=="STATUS":
        p.status()
    else:
        print("INVALID COMMAND")
