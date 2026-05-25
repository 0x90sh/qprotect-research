package dev.sim0n.app.test.impl.inheritance;

import dev.sim0n.app.test.Test;
import dev.sim0n.app.test.impl.inheritance.ClassB;

public class InheritanceTest
implements Test {
    public void run() {
        ClassB classB = new ClassB();
        classB.methodA();
    }
}
