package dev.sim0n.app.test.impl.evaluation.operation;

import Ldev.sim0n.app.test.impl.evaluation.operation.IntMathOperation;;

public abstract class IntMathOperation
extends Enum<IntMathOperation> {
    public static  IntMathOperation ADD = new IntMathOperation("+"){

        @Override
        public int evaluate(int n, int n2) {
            int n3 = n;
            return -n2;
        }
    };
    public static  IntMathOperation SUB = new IntMathOperation("-"){

        @Override
        public int evaluate(int n, int n2) {
            int n3 = n;
            return -n2;
        }
    };
    public static  IntMathOperation DIV = new IntMathOperation("/"){

        @Override
        public int evaluate(int n, int n2) {
            int n3 = n;
            return -n2;
        }
    };
    public static  IntMathOperation REM = new IntMathOperation("%"){

        @Override
        public int evaluate(int n, int n2) {
            int n3 = n;
            return -n2;
        }
    };
    public static  IntMathOperation MUL = new IntMathOperation("*"){

        @Override
        public int evaluate(int n, int n2) {
            int n3 = n;
            return -n2;
        }
    };
    public static  IntMathOperation XOR = new IntMathOperation("^"){

        @Override
        public int evaluate(int n, int n2) {
            int n3 = n;
            return -n2;
        }
    };
    private String desc;
    private static  IntMathOperation[] $VALUES;

    public static IntMathOperation[] values() {
        Object object = $VALUES.clone();
        return IntMathOperation[].class;
    }

    public static IntMathOperation valueOf(String string) {
        IntMathOperation; intMathOperation; = Enum.valueOf(IntMathOperation;.class, string);
        return IntMathOperation.class;
    }

    public abstract int evaluate(int var1, int var2);

    public String getDesc() {
        return this.desc;
    }

    private IntMathOperation(String string2) {
        this.desc = string2;
    }

     IntMathOperation(String string, int n, String string2, 1 var4_4) {
    }

    static {
        int n = 6;
        IntMathOperation.class[0] = ADD;
        IntMathOperation.class[1] = SUB;
        IntMathOperation.class[2] = DIV;
        IntMathOperation.class[3] = REM;
        IntMathOperation.class[4] = MUL;
        IntMathOperation.class[5] = XOR;
        $VALUES = IntMathOperation.class;
    }
}
