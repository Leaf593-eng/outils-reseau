import ipaddress

while True:
    saisie = input("Réseau (ex : 192.168.1.0/24) : ")
    try:
        reseau = ipaddress.ip_network(saisie, strict=False)
        break
    except ValueError:
        print("Saisie invalide, essaie par exemple 192.168.1.0/24")

print("Adresse réseau :", reseau.network_address)
print("Masque         :", reseau.netmask)
print("Broadcast      :", reseau.broadcast_address)
print("Hôtes (IPv4)   :", max(reseau.num_addresses - 2, 0))
