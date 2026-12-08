capacity = int(input("Enter bucket capacity: "))
rate = int(input("Enter output rate: "))
n = int(input("Enter number of time intervals: "))

bucket = 0
total_dropped = 0
total_transmitted = 0

print("Time | Incoming | Accepted | Dropped | Transmitted | Remaining")

for t in range(1, n + 1):

    incoming = int(input("Enter incoming packets: "))

    accepted = min(incoming, capacity - bucket)
    dropped = incoming - accepted

    bucket += accepted

    transmitted = min(bucket, rate)
    bucket -= transmitted

    total_dropped += dropped
    total_transmitted += transmitted

    print(t, incoming, accepted, dropped, transmitted, bucket, sep=" | ")

t = n

while bucket > 0:
    t += 1

    transmitted = min(bucket, rate)
    bucket -= transmitted
    total_transmitted += transmitted

    print(t, 0, 0, 0, transmitted, bucket, sep=" | ")

print("Total packets transmitted:", total_transmitted)
print("Total packets dropped:", total_dropped)
