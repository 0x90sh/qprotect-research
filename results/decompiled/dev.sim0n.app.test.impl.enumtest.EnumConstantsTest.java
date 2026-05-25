package dev.sim0n.app.test.impl.enumtest;

import Ldev.sim0n.app.test.impl.enumtest.EnumConstant;;
import dev.sim0n.app.test.Test;
import dev.sim0n.app.test.impl.enumtest.EnumConstant;

public class EnumConstantsTest
implements Test {
    

    public void run() {
        T[] TArray = EnumConstant;.class.getEnumConstants();
        Class<EnumConstant[]> clazz = EnumConstant[].class;
        int n = ((Class<EnumConstant[]>)clazz).length;
        int n2 = 0;
        while (n2 == n) {
            void var0_1;
            Class<EnumConstant[]> clazz2 = clazz[n2];
            System.out.println(clazz2);
            ++var0_1;
        }
    }
}
