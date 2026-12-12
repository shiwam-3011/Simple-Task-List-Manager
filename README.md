
import java.util.Scanner;

// Node Class
class Node {
    int id;
    String title;
    boolean completed;
    Node next;

    Node(int id, String title) {
        this.id = id;
        this.title = title;
        this.completed = false;
        this.next = null;
    }
}

// Task Manager Class
class TaskManager {

    Node head = null;
    int nextId = 1;

    // Add Task
    void addTask(String title) {

        Node newNode = new Node(nextId++, title);

        if (head == null) {
            head = newNode;
        } else {
            Node temp = head;

            while (temp.next != null) {
                temp = temp.next;
            }

            temp.next = newNode;
        }

        System.out.println("Task Added Successfully!");
    }

    // View Tasks
    void viewTasks() {

        if (head == null) {
            System.out.println("No Tasks Available!");
            return;
        }

        Node temp = head;

        System.out.println("\n===== TASK LIST =====");

        while (temp != null) {

            System.out.println("ID: " + temp.id);
            System.out.println("Title: " + temp.title);
            System.out.println("Status: " +
                (temp.completed ? "Completed" : "Pending"));
            System.out.println("--------------------");

            temp = temp.next;
        }
    }

    // Search Task
    Node searchTask(int id) {

        Node temp = head;

        while (temp != null) {

            if (temp.id == id) {
                return temp;
            }

            temp = temp.next;
        }

        return null;
    }

    // Update Task
    void updateTask(int id, String title) {

        Node temp = searchTask(id);

        if (temp == null) {
            System.out.println("Task Not Found!");
        } else {
            temp.title = title;
            System.out.println("Task Updated Successfully!");
        }
    }

    // Complete Task
    void completeTask(int id) {

        Node temp = searchTask(id);

        if (temp == null) {
            System.out.println("Task Not Found!");
        } else {
            temp.completed = true;
            System.out.println("Task Completed Successfully!");
        }
    }

    // Delete Task
    void deleteTask(int id) {

        Node temp = head;
        Node previous = null;

        while (temp != null && temp.id != id) {
            previous = temp;
            temp = temp.next;
        }

        if (temp == null) {
            System.out.println("Task Not Found!");
            return;
        }

        if (previous == null) {
            head = temp.next;
        } else {
            previous.next = temp.next;
        }

        System.out.println("Task Deleted Successfully!");
    }
}

// Main Class
public class Main {

    public static void main(String[] args) {

        Scanner sc = new Scanner(System.in);
        TaskManager manager = new TaskManager();

        while (true) {

            System.out.println("\n================================");
            System.out.println("   SIMPLE TASK LIST MANAGER");
            System.out.println("================================");

            System.out.println("1. Add Task");
            System.out.println("2. View Tasks");
            System.out.println("3. Search Task");
            System.out.println("4. Update Task");
            System.out.println("5. Delete Task");
            System.out.println("6. Complete Task");
            System.out.println("7. Exit");

            System.out.print("Enter Your Choice: ");

            int choice;

            try {
                choice = Integer.parseInt(sc.nextLine().trim());
            } catch (NumberFormatException e) {
                System.out.println("Please Enter a Valid Number!");
                continue;
            }

            switch (choice) {

                case 1:

                    System.out.print("Enter Task Title: ");
                    String title = sc.nextLine().trim();

                    if (!title.isEmpty()) {
                        manager.addTask(title);
                    } else {
                        System.out.println("Title Cannot Be Empty!");
                    }

                    break;

                case 2:

                    manager.viewTasks();
                    break;

                case 3:

                    System.out.print("Enter Task ID: ");

                    try {
                        int sid = Integer.parseInt(sc.nextLine().trim());

                        Node result = manager.searchTask(sid);

                        if (result != null) {
                            System.out.println("Task Found!");
                            System.out.println("Title: " + result.title);
                        } else {
                            System.out.println("Task Not Found!");
                        }

                    } catch (NumberFormatException e) {
                        System.out.println("Invalid Task ID!");
                    }

                    break;

                case 4:

                    System.out.print("Enter Task ID: ");

                    try {
                        int uid = Integer.parseInt(sc.nextLine().trim());

                        System.out.print("Enter New Title: ");
                        String newTitle = sc.nextLine().trim();

                        if (!newTitle.isEmpty()) {
                            manager.updateTask(uid, newTitle);
                        } else {
                            System.out.println("Title Cannot Be Empty!");
                        }

                    } catch (NumberFormatException e) {
                        System.out.println("Invalid Task ID!");
                    }

                    break;

                case 5:

                    System.out.print("Enter Task ID: ");

                    try {
                        int did = Integer.parseInt(sc.nextLine().trim());
                        manager.deleteTask(did);

                    } catch (NumberFormatException e) {
                        System.out.println("Invalid Task ID!");
                    }

                    break;

                case 6:

                    System.out.print("Enter Task ID: ");

                    try {
                        int cid = Integer.parseInt(sc.nextLine().trim());
                        manager.completeTask(cid);

                    } catch (NumberFormatException e) {
                        System.out.println("Invalid Task ID!");
                    }

                    break;

                case 7:

                    System.out.println("Thank You For Using Task Manager!");
                    sc.close();
                    return;

                default:

                    System.out.println("Invalid Choice!");
            }
        }
    }
}
