class ALU8Bit:
    def __init__(self):
        self.Z = 0
        self.S = 0
        self.C = 0
        self.V = 0

    def execute(self, opcode, val_a, val_b=0):
        a = val_a & 255
        b = val_b & 255

        result = 0

        self.C = 0
        self.V = 0

        if opcode == 0:
            raw_result = a + b
            result = raw_result & 255

            if raw_result > 255:
                self.C = 1

            if ((a ^ result) & (b ^ result) & 128):
                self.V = 1

        elif opcode == 1:
            raw_result = a - b
            result = raw_result & 255

            if a < b:
                self.C = 1

            if ((a ^ b) & (a ^ result) & 128):
                self.V = 1

        elif opcode == 2:
            result = a & b

        elif opcode == 3:
            result = a | b

        elif opcode == 4:
            result = a ^ b

        elif opcode == 5:
            result = (~a) & 255

        elif opcode == 6:
            raw_result = a << 1
            result = raw_result & 255

            if raw_result > 255:
                self.C = 1

        elif opcode == 7:
            self.C = a & 1
            result = a >> 1

        else:
            print("This opcode is incorrect!")
            return 0

        if result == 0:
            self.Z = 1
        else:
            self.Z = 0

        if result & 128:
            self.S = 1
        else:
            self.S = 0

        return result

    def get_flags(self):
        return {
            "Z": self.Z,
            "S": self.S,
            "C": self.C,
            "V": self.V
        }
