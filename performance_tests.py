import timeit
import cProfile
from models import Cart, Book

def test_cart_performance_bug():
    """Test the inefficient cart total calculation"""
    print("\n=== Testing Cart Performance Bug ===")
    
    cart = Cart()
    # Add books with high quantities to show the performance issue
    for i in range(10):
        book = Book(f"Book {i}", "Fiction", 10.0, f"/images/book{i}.jpg")
        cart.add_book(book, 100)  # High quantities amplify the bug
    
    # Time the inefficient method
    def get_total_inefficient():
        return cart.get_total_price()
    
    # Time efficient version
    def get_total_efficient():
        total = 0
        for item in cart.items.values():
            total += item.book.price * item.quantity
        return total
    
    inefficient_time = timeit.timeit(get_total_inefficient, number=1000)
    efficient_time = timeit.timeit(get_total_efficient, number=1000)
    
    print(f"Inefficient method: {inefficient_time:.6f} seconds")
    print(f"Efficient method: {efficient_time:.6f} seconds")
    print(f"Performance improvement: {inefficient_time/efficient_time:.2f}x faster")

if __name__ == '__main__':
    test_cart_performance_bug()
