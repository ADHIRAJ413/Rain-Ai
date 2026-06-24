import os
import sys

# Constants and Data
CITY_MONTHLY_AVG = {
    "Ahmedabad": [2, 1, 1, 2, 7, 100, 290, 250, 150, 30, 5, 2],
    "Bengaluru": [3, 6, 15, 45, 110, 105, 115, 170, 215, 170, 60, 15],
    "Chennai": [25, 5, 5, 15, 40, 60, 100, 150, 140, 280, 400, 190],
    "Delhi": [18, 22, 15, 12, 15, 75, 210, 230, 125, 20, 5, 10],
    "Hyderabad": [5, 10, 15, 25, 30, 110, 180, 160, 170, 100, 25, 5],
    "Mumbai": [1, 1, 1, 1, 15, 520, 800, 550, 320, 90, 10, 2],
    "Pune": [1, 1, 2, 8, 30, 150, 200, 140, 150, 80, 20, 5],
}

MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

def calculate_potential(city, month_idx, area_sqft, efficiency=0.8):
    """Calculate harvestable rainwater in litres."""
    rainfall_mm = CITY_MONTHLY_AVG.get(city, [0]*12)[month_idx]
    area_m2 = area_sqft * 0.0929
    litres = rainfall_mm * area_m2 * efficiency
    return litres, rainfall_mm

def simple_rag(query):
    """Simple keyword-based response for now, integrated with actual RAG if built."""
    from rag.query import get_rag_response
    result = get_rag_response(query)
    return result.get("answer", "No answer found.")

def main():
    print("="*50)
    print("🌊 RainAI: Urban Rainwater Harvesting Estimator 🌊")
    print("="*50)
    
    print("\n[1] Calculate Harvesting Potential")
    print("[2] Ask AI Advisor (RAG)")
    print("[3] Exit")
    
    choice = input("\nSelect an option: ")
    
    if choice == "1":
        print("\nCities:", ", ".join(CITY_MONTHLY_AVG.keys()))
        city = input("Enter City: ").strip()
        if city not in CITY_MONTHLY_AVG:
            print("City not found. Using default average.")
            city = "Delhi"
            
        area = float(input("Enter Rooftop Area (sq ft): "))
        month = input("Enter Month (e.g., Jul, Aug): ").strip()
        month_idx = MONTHS.index(month) if month in MONTHS else 6
        
        litres, mm = calculate_potential(city, month_idx, area)
        print(f"\n✅ Results for {city} in {MONTHS[month_idx]}:")
        print(f"   Rainfall: {mm} mm")
        print(f"   Potential: {litres:.2f} Litres")
        print(f"   Tank Advice: A {round(litres/1000)*1000 if litres > 1000 else 500}L tank is recommended.")
        
    elif choice == "2":
        query = input("\nAsk your question: ")
        print(f"\n🔍 Searching IBM Granite knowledge base...")
        try:
            response = simple_rag(query)
            print(f"\n🤖 IBM Granite AI: {response}")
        except Exception as e:
            print(f"\n❌ AI Advisor search failed: {e}")
            print("Tip: Ask about 'IS 15797' or 'tank maintenance'.")
            
    elif choice == "3":
        print("Goodbye!")
        sys.exit()
    else:
        print("Invalid choice.")

if __name__ == "__main__":
    while True:
        main()
        cont = input("\nPress Enter to continue or 'q' to quit: ")
        if cont.lower() == 'q':
            break
