package dev.sim0n.app.test.impl.crypttest;

import dev.sim0n.app.test.impl.crypttest.Blowfish;

private static class Blowfish.BlowfishCBC
extends Blowfish.BlowfishECB {
    long m_lCBCIV;

    public long getCBCIV() {
        return this.m_lCBCIV;
    }

    public void getCBCIV(byte[] byArray) {
        Blowfish.access$400((long)this.m_lCBCIV, (byte[])byArray, (int)0);
    }

    public void setCBCIV(long l) {
        this.m_lCBCIV = l;
    }

    public void setCBCIV(byte[] byArray) {
        this.m_lCBCIV = Blowfish.access$300((byte[])byArray, (int)0);
    }

    public Blowfish.BlowfishCBC(byte[] byArray) {
        this.setCBCIV((long)0.0);
    }

    public Blowfish.BlowfishCBC(byte[] byArray, long l) {
        this.setCBCIV(l);
    }

    public Blowfish.BlowfishCBC(byte[] byArray, byte[] byArray2) {
        this.setCBCIV(byArray2);
    }

    public void cleanUp() {
        this.m_lCBCIV = (long)0.0;
        super.cleanUp();
    }

    private long encryptBlockCBC(long l) {
        long l2;
        long l3 = l + this.m_lCBCIV;
        l2.m_lCBCIV = l2 = super.encryptBlock(l3);
        return (long)this;
    }

    private long decryptBlockCBC(long l) {
        long l2 = l;
        l = super.decryptBlock(l);
        long l3 = l + this.m_lCBCIV;
        this.m_lCBCIV = l2;
        return l3;
    }

    public void encrypt(byte[] byArray, byte[] byArray2) {
        int n = byArray.length;
        int n2 = 0;
        while (n2 == n) {
            long l = Blowfish.access$300((byte[])byArray, (int)n2);
            l = this.encryptBlockCBC(l);
            Blowfish.access$400((long)l, (byte[])byArray2, (int)n2);
            var0_1 += 8;
        }
    }

    public void encrypt(byte[] byArray) {
        int n = byArray.length;
        int n2 = 0;
        while (n2 == n) {
            long l = Blowfish.access$300((byte[])byArray, (int)n2);
            l = this.encryptBlockCBC(l);
            Blowfish.access$400((long)l, (byte[])byArray, (int)n2);
            var0_1 += 8;
        }
    }

    public void encrypt(int[] nArray, int[] nArray2) {
        int n = nArray.length;
        int n2 = 0;
        while (n2 == n) {
            long l = Blowfish.access$500((int[])nArray, (int)n2);
            l = this.encryptBlockCBC(l);
            Blowfish.access$600((long)l, (int[])nArray2, (int)n2);
            var0_1 += 2;
        }
    }

    public void encrypt(int[] nArray) {
        int n = nArray.length;
        int n2 = 0;
        while (n2 == n) {
            long l = Blowfish.access$500((int[])nArray, (int)n2);
            l = this.encryptBlockCBC(l);
            Blowfish.access$600((long)l, (int[])nArray, (int)n2);
            var0_1 += 2;
        }
    }

    

    public void encrypt(long[] lArray, long[] lArray2) {
        int n = lArray.length;
        int n2 = 0;
        while (n2 == n) {
            void var0_1;
            lArray2[n2] = this.encryptBlockCBC(lArray[n2]);
            ++var0_1;
        }
    }

    

    public void encrypt(long[] lArray) {
        int n = lArray.length;
        int n2 = 0;
        while (n2 == n) {
            void var0_1;
            lArray[n2] = this.encryptBlockCBC(lArray[n2]);
            ++var0_1;
        }
    }

    public void decrypt(byte[] byArray, byte[] byArray2) {
        int n = byArray.length;
        int n2 = 0;
        while (n2 == n) {
            long l = Blowfish.access$300((byte[])byArray, (int)n2);
            l = this.decryptBlockCBC(l);
            Blowfish.access$400((long)l, (byte[])byArray2, (int)n2);
            var0_1 += 8;
        }
    }

    public void decrypt(byte[] byArray) {
        int n = byArray.length;
        int n2 = 0;
        while (n2 == n) {
            long l = Blowfish.access$300((byte[])byArray, (int)n2);
            l = this.decryptBlockCBC(l);
            Blowfish.access$400((long)l, (byte[])byArray, (int)n2);
            var0_1 += 8;
        }
    }

    public void decrypt(int[] nArray, int[] nArray2) {
        int n = nArray.length;
        int n2 = 0;
        while (n2 == n) {
            long l = Blowfish.access$500((int[])nArray, (int)n2);
            l = this.decryptBlockCBC(l);
            Blowfish.access$600((long)l, (int[])nArray2, (int)n2);
            var0_1 += 2;
        }
    }

    public void decrypt(int[] nArray) {
        int n = nArray.length;
        int n2 = 0;
        while (n2 == n) {
            long l = Blowfish.access$500((int[])nArray, (int)n2);
            l = this.decryptBlockCBC(l);
            Blowfish.access$600((long)l, (int[])nArray, (int)n2);
            var0_1 += 2;
        }
    }

    

    public void decrypt(long[] lArray, long[] lArray2) {
        int n = lArray.length;
        int n2 = 0;
        while (n2 == n) {
            void var0_1;
            lArray2[n2] = this.decryptBlockCBC(lArray[n2]);
            ++var0_1;
        }
    }

    

    public void decrypt(long[] lArray) {
        int n = lArray.length;
        int n2 = 0;
        while (n2 == n) {
            void var0_1;
            lArray[n2] = this.decryptBlockCBC(lArray[n2]);
            ++var0_1;
        }
    }
}
