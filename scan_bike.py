import os
import sys
import time
import numpy as np

def run_scan_gta6():
    print("\n" + "="*60)
    print("🛰️  [GTA 6 EYE IN THE SKY - INITIALIZING SCANNER...]")
    time.sleep(1)
    print("🎯 [TARGET ACQUIRED: PROCESSING VEHICLE VISION...]")
    time.sleep(1.5)

    cars_database = [
        {"brand": "HONDA", "model": "CIVIC TYPE R (FL5)", "color": "Championship White", "lock": "LOCKED (🔒)", "value": "$45,000", "status": "CLEAN"},
        {"brand": "HONDA", "model": "ACCORD e:HEV", "color": "Meteoroid Gray Metallic", "lock": "UNLOCKED (🔓)", "value": "$38,000", "status": "SUSPICIOUS"},
        {"brand": "HONDA", "model": "HR-V RS", "color": "Ignite Red Metallic", "lock": "LOCKED (🔒)", "value": "$28,000", "status": "CLEAN"},
        {"brand": "HONDA", "model": "CITY HATCHBACK", "color": "Sonic Gray Pearl", "lock": "UNLOCKED (🔓)", "value": "$19,000", "status": "WANTED VEHICLE 🚨"}
    ]

    scanned_car = cars_database[np.random.randint(0, len(cars_database))]
    print("\n📋 [GTA 6 VEHICLE SCAN REPORT]")
    print(f"🚘 BRAND/🏎️ MANUFACTURER : {scanned_car['brand']}")
    print(f"📦 VEHICLE MODEL        : {scanned_car['model']}")
    print(f"🎨 EXTERIOR COLOR       : {scanned_car['color']}")
    print(f"🔒 SECURITY LOCK STATUS : {scanned_car['lock']}")
    print(f"💰 ESTIMATED VALUE      : {scanned_car['value']}")
    print(f"⚠️ REGISTRATION STATUS  : {scanned_car['status']}")
    print("-"*60)
    print("[+] AI สแกนเจาะข้อมูลระบบรถสไตล์ GTA 6 สำเร็จ!")
    print("="*60 + "\n")

def obd_read_dtc():
    print("\n" + "="*50)
    print("[-] กำลังเชื่อมต่อกล่อง OBD2 ผ่าน Bluetooth...")
    time.sleep(1.5)
    print("[+] การเชื่อมต่อกล่อง ECU สำเร็จ!")
    print("[-] กำลังอ่านรหัสข้อผิดพลาด (DTC Error Codes)...")
    time.sleep(1)
    print("\n🚨 [พบโค้ดปัญหาจำนวน 1 รายการ]")
    print("📍 Code: P0117 - Engine Coolant Temperature Sensor Circuit Low")
    print("💡 อาการ: เซนเซอร์วัดความร้อนน้ำหล่อเย็นมีปัญหา/ไฟรูปเครื่องยนต์โชว์")
    print("="*50 + "\n")

def obd_clear_dtc():
    print("\n" + "="*50)
    print("[-] กำลังส่งคำสั่งล้างรหัสข้อผิดพลาด (Clear DTC)...")
    time.sleep(2)
    print("[🎉] ลบโค้ดเสร็จสิ้น! ไฟรูปเครื่องยนต์บนหน้าปัดดับลงแล้ว")
    print("="*50 + "\n")

def main_menu():
    while True:
        print("*"*50)
        print("   🎮  CAR DIAGNOSTIC & GTA 6 SCANNER SUITE v4.5  ")
        print("*"*50)
        print(" [1] 📸 สแกนวิเคราะห์รถยนต์ระบบล้ำยุค [ GTA 6 STYLE ]")
        print(" [2] 🔍 อ่านโค้ดเช็กไฟเครื่องโชว์ (Read DTC Error)")
        print(" [3] 🗑️  ลบโค้ดล้างไฟเครื่องยนต์ (Clear DTC Error)")
        print(" [4] ❌ ปิดโปรแกรมแอปพลิเคชัน")
        print("-"*50)

        choice = input("เลือกเมนูที่ต้องการทำงาน [1-4]: ").strip()

        if choice == '1':
            run_scan_gta6()
        elif choice == '2':
            obd_read_dtc()
        elif choice == '3':
            obd_clear_dtc()
        elif choice == '4':
            print("\nปิดการทำงานระบบสแกนรถยนต์เซฟเฮาส์เรียบร้อย สวัสดีครับ...\n")
            break
        else:
            print("\n# หมายเลขไม่ถูกต้อง กรุณาเลือก 1-4 ครับ\n")

if __name__ == "__main__":
    main_menu()
