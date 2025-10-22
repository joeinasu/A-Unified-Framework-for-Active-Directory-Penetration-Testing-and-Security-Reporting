import socket
import json
from ldap3 import Server, Connection, ALL, ANONYMOUS, NTLM, SUBTREE
from ldap3.core.exceptions import LDAPSocketOpenError

def check_ldap_port(ip, port=389):
    try:
        with socket.create_connection((ip, port), timeout=5):
            return True
    except socket.error:
        return False

def attempt_anonymous_bind(ip):
    try:
        server = Server(ip, get_info=ALL)
        conn = Connection(server, authentication=ANONYMOUS)
        if conn.bind():
            conn.search(search_base='',
                        search_filter='(objectClass=*)',
                        search_scope='BASE',
                        attributes=['*'])
            return {"anonymous_bind_allowed": True, "entries": [str(e) for e in conn.entries]}
        else:
            return {"anonymous_bind_allowed": False, "error": conn.last_error}
    except LDAPSocketOpenError as e:
        return {"anonymous_bind_allowed": False, "error": str(e)}

def perform_ldap_enum(ip):
    result = {"ldap_port_open": check_ldap_port(ip)}
    if result["ldap_port_open"]:
        result["anonymous_bind"] = attempt_anonymous_bind(ip)
    else:
        result["anonymous_bind"] = {"error": "Port closed"}
    with open("ldap_attack_results.json", "w") as f:
        json.dump(result, f, indent=4)
    #print("LDAP attack results saved to ldap_attack_results.json")
    print(result)
    return result

if __name__ == "__main__":
    perform_ldap_enum(target_ip)