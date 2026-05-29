import ctypes
import screen_brightness_control as sb
from ctypes import cast, POINTER
from comtypes import CLSCTX_ALL
from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume

def lock_pc():
    try:
        ctypes.windll.user32.LockWorkStation()
        return "Pc locked successfully"
    except Exception as e:
        print(f"error: {e}")
        return "I encountered an error while locking PC"

def set_brightness(level):
    try:
        level = max(0, min(100, int(level)))
        sb.set_brightness(level)
        return f"Brightness set successfully to {level} percent"
    except Exception as e:
        print(f"error: {e}")
        return "I encountered an error while setting brightness"

def set_volume(level):
    try:
        devices = AudioUtilities.GetSpeakers()
        try:
            interface = devices.EndpointVolume
            volume = cast(interface, POINTER(IAudioEndpointVolume))
        except AttributeError:
            interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
            volume = cast(interface, POINTER(IAudioEndpointVolume))
        level = max(0, min(100, int(level)))
        scalar_volume = level / 100.0
        volume.SetMasterVolumeLevelScalar(scalar_volume, None)
        return f"Volume set successfully to {level} percent"
    except Exception as e:
        print(f"error: {e}")
        return "I encountered an error while setting volume"