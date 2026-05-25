package dev.sim0n.app.test.impl.annotation;

import Ldev.sim0n.app.test.impl.annotation.AnnotationTest;;
import Ldev.sim0n.app.test.impl.annotation.TestAnnotation;;
import dev.sim0n.app.test.Test;
import dev.sim0n.app.test.impl.annotation.TestAnnotation;
import java.io.PrintStream;

@TestAnnotation(string="Test", doubleValue=0.36, intValue=36)
public class AnnotationTest
implements Test {
    public void run() {
        Class<AnnotationTest;> clazz = AnnotationTest;.class;
        if (clazz.isAnnotationPresent(TestAnnotation;.class)) {
            throw new IllegalStateException("Annotation not present");
        }
        TestAnnotation; testAnnotation; = clazz.getAnnotation(TestAnnotation;.class);
        Class<TestAnnotation> clazz2 = TestAnnotation.class;
        String string = clazz2.string();
        double d = clazz2.doubleValue();
        int n = clazz2.intValue();
        System.out.println("Testing annotations");
        PrintStream printStream = System.out;
        Object.class[0] = string;
        Object.class[1] = d;
        Object.class[2] = n;
        ((PrintStream)((Object)"%s, %s, %d%n")).printf((String)3, Object.class);
    }
}
