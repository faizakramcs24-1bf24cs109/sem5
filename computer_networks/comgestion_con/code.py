capacity = 5
rate = 2
packets = [3, 4, 5, 1, 4]

bucket = 0
total_sent = 0
total_dropped = 0

print("Time | Incoming | Accepted | Dropped | Sent | Remaining")

for t, incoming in enumerate(packets, 1):

    accepted = min(incoming, capacity - bucket)
    dropped = incoming - accepted

    bucket += accepted

    sent = min(bucket, rate)
    bucket -= sent

    total_sent += sent
    total_dropped += dropped

    print(t, incoming, accepted, dropped,
          sent, bucket, sep=" | ")

t = len(packets)

while bucket > 0:
    t += 1

    sent = min(bucket, rate)
    bucket -= sent
    total_sent += sent

    print(t, 0, 0, 0, sent, bucket, sep=" | ")

print("Total packets transmitted:", total_sent)
print("Total packets dropped:", total_dropped)
