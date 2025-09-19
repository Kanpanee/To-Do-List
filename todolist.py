def main():

    """ฟังก์ชันหลักของโปรแกรม To-Do List"""

    todo_list = []

    print("=== โปรแกรม To-Do List ===")

    print("คำสั่งที่ใช้ได้:")

    print("- add <งาน> : เพิ่มงานใหม่")

    print("- list : ดูรายการงานทั้งหมด")

    print("- remove <หมายเลข> : ลบงานตามหมายเลข")

    print("- exit : ออกจากโปรแกรม")

    while True:

        print("\n" + "="*40)

        command = input("กรุณาใส่คำสั่ง: ").strip()

        if command.lower() == "exit":

            print("ขอบคุณที่ใช้โปรแกรม To-Do List!")

            break

        elif command.lower() == "list":

            if not todo_list:

                print("ไม่มีงานในรายการ")

            else:

                print("รายการงานทั้งหมด:")

                for i, task in enumerate(todo_list, 1):

                    print(f"{i}. {task}")

        elif command.lower().startswith("add "):

            task = command[4:].strip()

            if task:

                todo_list.append(task)

                print(f"เพิ่มงาน '{task}' เรียบร้อยแล้ว")

            else:

                print("กรุณาใส่ชื่องานที่ต้องการเพิ่ม")

        elif command.lower().startswith("remove "):

            try:

                task_num = int(command[7:].strip())

                if 1 <= task_num <= len(todo_list):

                    removed_task = todo_list.pop(task_num - 1)

                    print(f"ลบงาน '{removed_task}' เรียบร้อยแล้ว")

                else:

                    print(f"หมายเลขงานไม่ถูกต้อง กรุณาใส่หมายเลข 1-{len(todo_list)}")

            except ValueError:

                print("กรุณาใส่หมายเลขงานที่ถูกต้อง")

        else:

            print("คำสั่งไม่ถูกต้อง กรุณาลองใหม่")
 
if __name__ == "__main__":

    main()
 