class Server:
    instance_count = 0 

    def __init__(self, name, ip):
        self._name = name
        self._ip = ip
        Server.instance_count += 1

    def ping(self):
        print(f"Pinging {self._name} at {self._ip} ... success")

    @staticmethod
    def validate_ip(ip):
        import re
        return re.match(r"^\d{1,3}(\.\d{1,3}){3}$", ip) is not None

    @property
    def ip(self):
        return self._ip

    @ip.setter
    def ip(self, value):
        if Server.validate_ip(value):
            self._ip = value
        else:
            raise ValueError("Invalid IP format.")


s = Server("MainServer", "192.168.0.1")
s.ping()



class DatabaseServer(Server):
    def __init__(self, name, ip, engine):
        super().__init__(name, ip)
        self.engine = engine
    
    def backup(self):
        print(f"Backing up database on {self._name} using {self.engine} engine ... Done!")

    def ping(self):
        print(f"DB Server {self._name} at {self._ip} : Secure ping ... SUCCESS!!")


db = DatabaseServer("DBServer1", "10.0.0.2", "PostgreSQL")
db.ping()
db.backup()





class WebServer(Server):
    
    def deploy(self):
        print(f"Deploying web app on {self._name} ... Done")
    
    def restart(self):
        print(f"Restarting web server {self._name} ... Done")

    def info(self):
        print(f"WebServer: {self._name} | IP: {self._ip}")

ws = WebServer("WebServer1", "10.0.0.3")
ws.deploy()
ws.restart()
ws.ping()

servers = [s, db, ws]
for server in servers:
    server.ping()