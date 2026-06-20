import hashlib
import bisect
from collections import Counter
import matplotlib.pyplot as plt
import seaborn as sns


class ConsistentHashRing:
    def __init__(self, virtual_nodes = 100):
        self.virtual_nodes = virtual_nodes
        self.ring = []# List of sorted hashes representing the ring
        self.server_map = {} # Maps a hash back to the physical server name

    def _hash(self, key:str) -> int:
        """Helper function to generate a large integer hash using MD5"""
        return int(hashlib.md5(key.encode('utf-8')).hexdigest(),16)
    
    def add_server(self, server_name:str):
        """Adds server to the ring using Virtual nodes"""
        for i in range(self.virtual_nodes):
            # Create a virtual node name (e.g., "Server A#0", "Server A#1")
            v_node_key = f"{server_name}#{i}"
            v_node_hash = self._hash(v_node_key)

            #place the virtual node on the ring
            self.ring.append(v_node_hash)
            self.server_map[v_node_hash] = server_name
        
        # Sort the ring so we can easily find the "next clockwise" node
        self.ring.sort()

    def get_server(self, key:str) -> str:
        """Routes a Data Key to the next available clockwise server"""
        if not self.ring:
            return None
        
        key_hash = self._hash(key)

        # bisect finds the index where our key_hash fits in the sorted ring.
        # This is exactly the same as "moving clockwise" until we hit a node!
        idx = bisect.bisect(self.ring, key_hash)

        # If the index is equal to the length of the ring, it means we went
        # past the very last server. We just wrap around to the 0th index!
        if idx == len(self.ring):
            idx = 0
            
        return self.server_map[self.ring[idx]]

def simulate_traffic(v_nodes: int, num_requests=100000):
    """Simulates 100,000 user requests and returns the distribution."""
    ring = ConsistentHashRing(virtual_nodes=v_nodes)
    
    # Add 4 Physical Servers to our ring
    for server in ["Server A", "Server B", "Server C", "Server D"]:
        ring.add_server(server)
        
    counts = Counter()
    
    # Simulate 100,000 random users generating data
    for i in range(num_requests):
        user_ip = f"User_IP_{i}"
        assigned_server = ring.get_server(user_ip)
        counts[assigned_server] += 1
        
    print(f"\n--- Distribution with {v_nodes} Virtual Node(s) per Server ---")
    for server in sorted(counts.keys()):
        percentage = (counts[server] / num_requests) * 100
        print(f"{server}: {counts[server]:,} requests ({percentage:.1f}%)")
        
    return counts

if __name__ == "__main__":
    print("Starting System Design Simulation...")
    print("Calculating... please wait a few seconds.")
    
    # Test 1: The Flaw (1 physical node = 1 point on the ring)
    counts_flawed = simulate_traffic(v_nodes=1)
    
    # Test 2: The Fix (100 virtual nodes per server)
    counts_fixed = simulate_traffic(v_nodes=100)
    
    # --- Visualization using Seaborn ---
    servers = ["Server A", "Server B", "Server C", "Server D"]
    
    # Extract data in the correct order for the charts
    data_flawed = [counts_flawed.get(s, 0) for s in servers]
    data_fixed = [counts_fixed.get(s, 0) for s in servers]
    
    # Set a beautiful modern theme
    sns.set_theme(style="whitegrid")
    
    # Create a side-by-side bar chart comparison
    fig, axes = plt.subplots(1, 2, figsize=(14, 6))
    
    # Calculate the max Y value so both charts share the exact same scale
    max_y = max(max(data_flawed), max(data_fixed)) * 1.1
    
    # Chart 1: The Flaw (Using a fiery color palette to indicate the "Hotspot")
    sns.barplot(x=servers, y=data_flawed, ax=axes[0], hue=servers, palette="magma", legend=False)
    axes[0].set_title("The Flaw (1 Node per Server)\nNotice the massive data skew!", fontweight='bold', fontsize=14)
    axes[0].set_ylabel("Number of Requests", fontweight='bold')
    axes[0].set_ylim(0, max_y) 
    
    # Chart 2: The Fix (Using a cool, balanced palette)
    sns.barplot(x=servers, y=data_fixed, ax=axes[1], hue=servers, palette="viridis", legend=False)
    axes[1].set_title("The Fix (100 V-Nodes per Server)\nTraffic is balanced perfectly.", fontweight='bold', fontsize=14)
    axes[1].set_ylabel("Number of Requests", fontweight='bold')
    axes[1].set_ylim(0, max_y)
    
    plt.suptitle("Consistent Hashing: Traffic Distribution", fontsize=18, fontweight='bold')
    plt.tight_layout()
    
    print("\nOpening Seaborn visualization window...")
    plt.show()
