import shutil

def check_disk_space():
    print("--- Проверка свободного места на диске ---")
    total, used, free = shutil.disk_usage("C:\\")
    
    total_gb = total // (2**30)
    used_gb = used // (2**30)
    free_gb = free // (2**30)
    
    print(f"Всего места: {total_gb} ГБ")
    print(f"Занято: {used_gb} ГБ")
    print(f"Свободно: {free_gb} ГБ")
    
    if free_gb < 10:
        print("ВНИМАНИЕ: Осталось мало свободного места")

if __name__ == "__main__":
    check_disk_space()