from abc import ABC, abstractmethod
class SmartDevice(ABC):
    def show_device(self, name):
        self.name = name
        print("Device : ",self.name)
    @abstractmethod
    def turn_on(self):
        pass
class SmartLight(SmartDevice):
    def turn_on(self):
        print("SmartLight is On")
class SmartFan(SmartDevice):
    def turn_on(self):
        print("SmartFan is On")
class SmartSpeaker(SmartDevice):
    def turn_on(self):
        print("SmartSpeaker is On")
ob1 = SmartLight()
ob1.show_device("Smart Ceiling Lights")
ob1.turn_on()
ob2 = SmartFan()
ob2.show_device("Smart Ceiling Fan")
ob2.turn_on()
ob3 = SmartSpeaker()
ob3.show_device("Smart Speaker")
ob3.turn_on()
class SecurityCamera:
    def check_status(self):
        print("Security Cameras are Recording")
class DoorLock:
    def check_status(self):
        print("Door Lock is Secure")
ob_camera= SecurityCamera()
ob_doorlock = DoorLock()
for details in (ob_camera, ob_doorlock):
    details.check_status()




