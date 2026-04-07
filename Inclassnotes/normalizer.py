from pid import PID


def main():
    measurments = {1:5, 2:10, 3:15}
    pid_controller1 = PID(3,3,0)
    for m in measurments.values():
        pid_controller1(m,0.1)
        print(pid_controller1)


if __name__ == "__main__":
    main()