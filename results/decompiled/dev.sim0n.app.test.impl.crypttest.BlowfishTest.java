package dev.sim0n.app.test.impl.crypttest;

import dev.sim0n.app.test.Test;
import dev.sim0n.app.test.impl.crypttest.Blowfish;

public class BlowfishTest
implements Test {
    public void run() {
        System.out.println("Testing blowfish");
        Blowfish blowfish = new Blowfish("jHASf72183hjASf123");
        String string = "5f45e43ca774e1d2611c6fc31c7e4b11ef4780e0ba9ba304b9da8b28bc86582e6745624bb00bfbc7a71f97a1e708e13bcfd6f700d77216680a52dc1d16e3a9dc2747a26466eb273d";
        String string2 = blowfish.decryptString(string);
        String string3 = "5f45e43ca774e1d2611c6fc31c7e4b11ef4780e0ba9ba304b9da8b28bc86582e6745624bb00bfbc7a71f97a1e708e13bcfd6f700d77216680a52dc1d16e3a9dc2747a26466eb273d5f45e43ca774e1d2611c6fc31c7e4b11ef4780e0ba9ba304b9da8b28bc86582e6745624bb00bfbc7a71f97a1e708e13bcfd6f700d77216680a52dc1d16e3a9dc2747a26466eb273d";
        boolean bl = string3.equals(string + string);
        if (!bl) {
            throw new IllegalStateException("String comparison failed");
        }
        boolean bl2 = string2.equals("hello world 123 1605479835458");
        if (!bl2) {
            throw new IllegalStateException("String decryption failed");
        }
        System.out.println("Successfully tested blowfish");
    }
}
