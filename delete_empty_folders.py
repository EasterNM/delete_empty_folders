import os
import sys

# --- 1. ตั้งค่า Path ---
# โฟลเดอร์ที่จะเริ่มสแกน (คือที่ที่วางสคริปต์นี้)
SCAN_PATH = os.getcwd()
try:
    SCRIPT_NAME = os.path.basename(__file__)
except NameError:
    # (กันเหนียว กรณีรันใน interpreter)
    SCRIPT_NAME = "delete_empty_folders.py" 

print(f"--- Empty Folder Deleter ---")

# === [ส่วนที่แก้ไขตามคำขอ] ===
# ถามผู้ใช้เพื่อกำหนดโหมด DRY_RUN
choice = input("โหมดเริ่มต้นคือ 'ทดสอบ' (จะไม่ลบอะไร) \nคุณต้องการ 'ลบจริง' หรือไม่? (พิมพ์ 'y' เพื่อลบจริง / กดปุ่มอื่นเพื่อทดสอบ): ").strip().lower()

if choice == 'y':
    DRY_RUN = False
    print("!!! คำเตือน: โหมด [ลบจริง] ทำงาน !!!")
else:
    DRY_RUN = True
    print("เลือกโหมด [ทดสอบ] (ปลอดภัย)")
# === [จบส่วนที่แก้ไข] ===


print(f"สแกนที่: {SCAN_PATH}")
print("-" * 30)

# --- 2. เริ่มสแกน (แบบ Bottom-Up) ---
folders_deleted = 0
folders_scanned = 0

# เราใช้ topdown=False เพื่อให้มันสแกนจาก "ข้างในสุด" ออกมา "ข้างนอก"
# นี่คือหัวใจสำคัญ: มันจะลบ C/D/E/ ก่อน แล้วค่อยลบ C/D/ แล้วค่อยลบ C/
for dirpath, dirnames, filenames in os.walk(SCAN_PATH, topdown=False):
    
    folders_scanned += 1

    # 1. ข้ามตัวสคริปต์เอง (ถ้ามันดันอยู่ในโฟลเดอร์ที่ถูกสแกน)
    if SCRIPT_NAME in filenames:
        filenames.remove(SCRIPT_NAME)

    # 2. ตรวจสอบว่า "ว่าง" หรือไม่
    # (ว่าง = ไม่มีโฟลเดอร์ย่อย และ ไม่มีไฟล์)
    if not dirnames and not filenames:
        
        # 3. อย่าลบโฟลเดอร์หลักที่รันสคริปต์
        if dirpath == SCAN_PATH:
            # print(f"Skipped (Root Folder): {dirpath}") # (Uncomment ได้ถ้าอยากเห็น)
            continue

        print(f"[{'DRY RUN' if DRY_RUN else 'DELETING'}]")
        print(f"  -> {dirpath}")
        
        # 4. ลบจริง (ถ้าปิด DRY_RUN)
        if not DRY_RUN:
            try:
                os.rmdir(dirpath)
                folders_deleted += 1
            except OSError as e:
                # อาจเกิด Error ถ้าไฟล์/โฟลเดอร์ถูกใช้งานอยู่ หรือไม่มีสิทธิ์
                print(f"  !! ERROR: ไม่สามารถลบได้: {e}")
            except Exception as e:
                print(f"  !! ERROR: {e}")

print("-" * 30)
if DRY_RUN:
    print(f"✅ ทดสอบเสร็จสิ้น (สแกน {folders_scanned} โฟลเดอร์)")
    print("ยังไม่มีอะไรถูกลบ (หากต้องการลบจริง ให้รันใหม่และพิมพ์ 'y')")
else:
    print(f"✅ ลบโฟลเดอร์ว่างทั้งหมด {folders_deleted} โฟลเดอร์ เรียบร้อย!")