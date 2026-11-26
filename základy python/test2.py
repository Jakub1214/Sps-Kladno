oblibenefilmy = ["Matrix","Logan"]

for i in range(3):    
    film = input("Napiste nazev oblibenych filmu:")
    
    oblibenefilmy.append(film)

print("\nTvoje oblibene filmy jsou")

for film in oblibenefilmy:

    print(film)
print(f"\nPocet filmu seznamu: {len(oblibenefilmy)}")
    
