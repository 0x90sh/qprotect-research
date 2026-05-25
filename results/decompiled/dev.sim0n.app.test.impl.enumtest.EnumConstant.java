package dev.sim0n.app.test.impl.enumtest;

import Ldev.sim0n.app.test.impl.enumtest.EnumConstant;;

public final class EnumConstant
extends Enum<EnumConstant> {
    public static  EnumConstant HELLO = new EnumConstant();
    public static  EnumConstant WORLD = new EnumConstant();
    public static  EnumConstant FROM = new EnumConstant();
    public static  EnumConstant ENUM = new EnumConstant();
    private static  EnumConstant[] $VALUES;

    public static EnumConstant[] values() {
        Object object = $VALUES.clone();
        return EnumConstant[].class;
    }

    public static EnumConstant valueOf(String string) {
        EnumConstant; enumConstant; = Enum.valueOf(EnumConstant;.class, string);
        return EnumConstant.class;
    }

    static {
        int n = 4;
        EnumConstant.class[0] = HELLO;
        EnumConstant.class[1] = WORLD;
        EnumConstant.class[2] = FROM;
        EnumConstant.class[3] = ENUM;
        $VALUES = EnumConstant.class;
    }
}
