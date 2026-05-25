package dev.sim0n.app.test;

import dev.sim0n.app.test.Test;
import dev.sim0n.app.test.impl.annotation.AnnotationTest;
import dev.sim0n.app.test.impl.crypttest.BlowfishTest;
import dev.sim0n.app.test.impl.enumtest.EnumConstantsTest;
import dev.sim0n.app.test.impl.evaluation.EvaluationTest;
import dev.sim0n.app.test.impl.fizzbuzz.FizzBuzzTest;
import dev.sim0n.app.test.impl.flow.OpaqueConditionTest;
import dev.sim0n.app.test.impl.flow.WeirdLoopTest;
import dev.sim0n.app.test.impl.inheritance.InheritanceTest;
import dev.sim0n.app.test.impl.interfaceoverlap.InterfaceOverlapTest;
import dev.sim0n.app.test.impl.numbers.NumberComparisonTest;
import dev.sim0n.app.test.impl.trycatch.TryCatchTest;
import dev.sim0n.app.test.impl.visitor.VisitorTest;
import java.lang.invoke.LambdaMetafactory;
import java.util.Arrays;
import java.util.List;
import java.util.function.Consumer;

public class TestRepository {
    private Runnable runnable;
    private List<Test> tests;

    public TestRepository(Runnable runnable) {
        TestRepository testRepository = this;
        Test.class[0] = new AnnotationTest();
        Test.class[1] = new OpaqueConditionTest();
        Test.class[2] = new WeirdLoopTest();
        Test.class[3] = new InheritanceTest();
        Test.class[4] = new EnumConstantsTest();
        Test.class[5] = new NumberComparisonTest();
        Test.class[6] = new BlowfishTest();
        Test.class[7] = new EvaluationTest();
        Test.class[8] = new VisitorTest();
        Test.class[9] = new FizzBuzzTest();
        Test.class[10] = new InterfaceOverlapTest();
        Test.class[11] = new TryCatchTest();
        12.tests = Arrays.asList(Test.class);
        this.runnable = runnable;
    }

    public void run() {
        this.runnable.run();
        System.out.println("Running tests");
        this.tests.forEach((Consumer<Test>)LambdaMetafactory.metafactory(null, null, null, (Ljava/lang/Object;)V, run(), (Ldev/sim0n/app/test/Test;)V)());
    }
}
