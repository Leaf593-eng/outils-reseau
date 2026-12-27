import ipaddress

saisie = input("Réseau (ex : 192.168.1.0/24) : ")
reseau = ipaddress.ip_network(saisie, strict=False)

print("Adresse réseau :", reseau.network_address)
print("Masque         :", reseau.netmask)
print("Broadcast      :", reseau.broadcast_address)
print("Hôtes (IPv4)   :", max(reseau.num_addresses - 2, 0))
while True:
    saisie = input("Réseau (ex : 192.168.1.0/24) : ")
    try:
        # à toi : créer le réseau
        break
    except ValueError:
        # à toi : afficher un message d'erreur
        pass
