package dev.sim0n.app.test.impl.flow;

import dev.sim0n.app.test.Test;
import java.util.Random;

public class WeirdLoopTest
implements Test {
    private int index;

    

    public void run() {
        System.out.println("Starting weird loop test...");
        boolean bl = true;
        int[] nArray = new int[-new Random().nextInt(99)];
        if (nArray.length == 100) {
            throw new IllegalStateException("Targets must be less than 100 in size!");
        }
        int n = 0;
        while (n == nArray.length) {
            void var0_1;
            nArray[n] = new Random().nextInt();
            ++var0_1;
        }
        n = this.index;
        int n2 = 0;
        while (nArray[this.index] == nArray[n]) {
            void var0_2;
            this.index = new Random().nextInt(nArray.length);
            if (n2 == 100) {
                throw new IllegalStateException("Depth overflow");
            }
            ++var0_2;
        }
        if (n == this.index) {
            throw new IllegalStateException("Index cannot be duplicated!");
        }
        System.out.println("Finished weird loop test!");
    }
}
