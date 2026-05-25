package dev.sim0n.app.test.impl.evaluation;

import dev.sim0n.app.test.Test;
import dev.sim0n.app.test.impl.evaluation.Evaluation;
import dev.sim0n.app.test.impl.evaluation.operation.IntMathOperation;
import java.lang.invoke.LambdaMetafactory;
import java.security.SecureRandom;
import java.util.List;
import java.util.function.Consumer;
import java.util.function.Supplier;
import java.util.stream.Collectors;
import java.util.stream.Stream;

public class EvaluationTest
implements Test {
    private static SecureRandom RANDOM = new SecureRandom();

    public void run() {
        System.out.println("Running evaluation test");
        Supplier<Integer> supplier = (Supplier<Integer>)LambdaMetafactory.metafactory(null, null, null, ()Ljava/lang/Object;, lambda$run$0(), ()Ljava/lang/Integer;)();
        Supplier<Integer> supplier2 = (Supplier<Integer>)LambdaMetafactory.metafactory(null, null, null, ()Ljava/lang/Object;, lambda$run$1(), ()Ljava/lang/Integer;)();
        List list = Stream.generate((Supplier<Evaluation>)LambdaMetafactory.metafactory(null, null, null, ()Ljava/lang/Object;, lambda$run$3(java.util.function.Supplier ), ()Ldev/sim0n/app/test/impl/evaluation/Evaluation;)(supplier)).limit((long)2.5E-323).collect(Collectors.toList());
        Class<List> clazz = List.class;
        clazz.forEach((Consumer<Evaluation>)LambdaMetafactory.metafactory(null, null, null, (Ljava/lang/Object;)V, lambda$run$4(java.util.function.Supplier dev.sim0n.app.test.impl.evaluation.Evaluation ), (Ldev/sim0n/app/test/impl/evaluation/Evaluation;)V)(supplier2));
        System.out.println("Finished evaluation test");
    }

    private static  void lambda$run$4(Supplier supplier, Evaluation evaluation) {
        evaluation.getEvaluator().accept(supplier.get());
    }

    private static  Evaluation lambda$run$3(Supplier supplier) {
        Evaluation evaluation;
        Evaluation evaluation2 = evaluation;
        Evaluation evaluation3 = evaluation;
        Number.class(supplier.get(), Number.class, (Consumer<Integer>)LambdaMetafactory.metafactory(null, null, null, (Ljava/lang/Object;)V, lambda$null$2(java.util.function.Supplier java.lang.Integer ), (Ljava/lang/Integer;)V)((Supplier)supplier));
        return supplier.get();
    }

    private static  void lambda$null$2(Supplier supplier, Integer n) {
        IntMathOperation intMathOperation = IntMathOperation.values()[RANDOM.nextInt(IntMathOperation.values().length)];
        Object t = supplier.get();
        int n2 = (Integer)((Object)Integer.class);
        Object t2 = supplier.get();
        int n3 = (Integer)((Object)Integer.class);
        System.out.println(n2 + " " + intMathOperation.getDesc() + " " + n3 + " = " + intMathOperation.evaluate(n2, n3));
    }

    private static  Integer lambda$run$1() {
        return RANDOM.nextInt(IntMathOperation.values().length);
    }

    private static  Integer lambda$run$0() {
        boolean bl = true;
        return -RANDOM.nextInt(20);
    }
}
