class Vacuum_cleaner:
    def brand(self):
        print("Dyson")

    def name(self):
        print("Dyson R2 Nurovi")
    
    def on(self):
        print("Vacuum cleaner is on")

class Security_camera:
    def brand(self):
        print("Ring")

    def name(self):
        print("Ring spotlight camera")

    def on(self):
        print("Security camera is on")

class smart_heating:
    def brand(self):
        print("Hive")

    def name(self):
        print("Hive Thermostat")

    def on(self):
        print("Thermostat is on")                  
  
class smart_light:
    def brand(self):
        print("Philips")

    def name(self):
        print("Philips Hue Nanoleaf")

    def on(self):
        print("Nanoleaf is on")   

smart_home_devices = [Vacuum_cleaner(), Security_camera(), smart_heating(), smart_light()]

for device in smart_home_devices:
    device.brand()
    device.name()

selected_device = str(input("Which device would you like to turn on: "))
if selected_device == "Vacuum cleaner":
    print(Vacuum_cleaner().on())
elif selected_device == "Security camera":
    print(Security_camera().on())
elif selected_device == "Thermostat":
    print(smart_heating().on())
elif selected_device == "Nanoleaf":
    print(smart_light().on())
    