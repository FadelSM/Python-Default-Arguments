import sys

class EvenStream(object):
    def __init__(self):
        self.current = 0
    def get_next(self):
        to_return = self.current
        self.current += 2
        return to_return

class OddStream(object):
    def __init__(self):
        self.current = 1
    def get_next(self):
        to_return = self.current
        self.current += 2
        return to_return

# --- BAGIAN YANG DI-DEBUG ---
def print_from_stream(n, stream=None):
    # Jika stream adalah None, kita buat instance baru agar 'current' mulai dari 0
    if stream is None:
        stream = EvenStream()
    
    for _ in range(n):
        print(stream.get_next())

# --- BAGIAN PEMBACA INPUT (Disesuaikan dengan format HackerRank) ---
def main():
    # Menggunakan stdin.readline agar lebih stabil di beberapa environment
    input_data = sys.stdin.read().splitlines()
    if not input_data:
        return
    
    queries = int(input_data[0])
    for i in range(1, queries + 1):
        line = input_data[i].split()
        stream_name = line[0]
        n = int(line[1])
        
        if stream_name == "even":
            print_from_stream(n)
        else:
            print_from_stream(n, OddStream())

if __name__ == "__main__":
    main()
