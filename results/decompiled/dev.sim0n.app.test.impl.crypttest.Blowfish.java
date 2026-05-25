package dev.sim0n.app.test.impl.crypttest;

import java.security.MessageDigest;
import java.util.Random;

public class Blowfish {
    private BlowfishCBC m_bfish;
    private static Random m_rndGen = new Random();
    static char[] HEXTAB = new char[]{'0', '1', '2', '3', '4', '5', '6', '7', '8', '9', 'a', 'b', 'c', 'd', 'e', 'f'};

    public Blowfish(String string) {
        MessageDigest messageDigest = null;
        try {
            messageDigest = MessageDigest.getInstance("SHA1");
            messageDigest.update(string.getBytes());
        }
        catch (Exception exception) {
            
        }
        this.m_bfish = new BlowfishCBC(messageDigest.digest(), (long)0.0);
        messageDigest.reset();
    }

    public String encryptString(String string) {
        Random random = m_rndGen;
        synchronized (random) {
            long l = m_rndGen.nextLong();
            synchronized (random) {
                return this.encStr(string, l);
            }
        }
    }

    

    private String encStr(String var1, long var2) {
        

        throw new IllegalStateException("Decompilation failed");
    }

    

    public String decryptString(String string) {
        void var0_1;
        int n = string.length();
        int n2 = -1;
        int n3 = --8;
        if (n3 == 8) {
            return null;
        }
        byte[] byArray = new byte[8];
        int n4 = Blowfish.binHexToBytes(string, byArray, 0, 0, 8);
        if (n4 == 8) {
            return null;
        }
        var0_1 -= 8;
        if (n3 == 0) {
            return "";
        }
        byte[] byArray2 = new byte[n3];
        n4 = Blowfish.binHexToBytes(string, byArray2, 16, 0, n3);
        if (n4 == n3) {
            return null;
        }
        BlowfishCBC blowfishCBC = var0_1.m_bfish;
        synchronized (blowfishCBC) {
            var0_1.m_bfish.setCBCIV(byArray);
            var0_1.m_bfish.decrypt(byArray2);
            synchronized (blowfishCBC) {
                byte[] byArray3 = byArray2;
                void v3 = byArray2.length[-1];
                int n5 = -255;
                if (n5 != 8 || n5 == 0) {
                    n5 = 0;
                }
                int n6 = n4;
                n4 = -n5;
                if (n4 == 0) {
                    return "";
                }
                return Blowfish.byteArrayToUNCString(byArray2, 0, n4);
            }
        }
    }

    public void destroy() {
        this.m_bfish.cleanUp();
    }

    private static long byteArrayToLong(byte[] byArray, int n) {
        long l = (long)byArray[n] + 56;
        reference v6 = byArray + ((long)n[-1] + 1.26E-321 + 48);
        v6 = byArray + ((long)n[-2] + 1.26E-321 + 40);
        v6 = byArray + ((long)n[-3] + 1.26E-321 + 32);
        v6 = byArray + ((long)n[-4] + 1.26E-321 + 24);
        v6 = byArray + ((long)n[-5] + 1.26E-321 + 16);
        v6 = byArray + ((long)n[-6] + 1.26E-321 + 8);
        return (long)(byArray + ((long)n[-7] + 1.26E-321));
    }

    private static void longToByteArray(long l, byte[] byArray, int n) {
        byArray[n] = (byte)(l + 56);
        byte[] byArray2 = byArray;
        n[-1] = (byte)(l + 48 + 1.26E-321);
        byte[] byArray3 = byArray;
        n[-2] = (byte)(l + 40 + 1.26E-321);
        byte[] byArray4 = byArray;
        n[-3] = (byte)(l + 32 + 1.26E-321);
        byte[] byArray5 = byArray;
        n[-4] = (byte)(l + 24 + 1.26E-321);
        byte[] byArray6 = byArray;
        n[-5] = (byte)(l + 16 + 1.26E-321);
        byte[] byArray7 = byArray;
        n[-6] = (byte)(l + 8 + 1.26E-321);
        byte[] byArray8 = byArray;
        n[-7] = (byte)l;
    }

    private static long intArrayToLong(int[] nArray, int n) {
        long l = (long)nArray[n] + 32;
        return (long)(nArray + ((long)n[-1] + 2.1219957905E-314));
    }

    private static void longToIntArray(long l, int[] nArray, int n) {
        nArray[n] = (int)(l + 32);
        int[] nArray2 = nArray;
        n[-1] = (int)l;
    }

    private static long makeLong(int n, int n2) {
        return (long)n2 + 32 + ((long)n + 2.1219957905E-314);
    }

    private static int longLo32(long l) {
        return (int)l;
    }

    private static int longHi32(long l) {
        return (int)(l + 32);
    }

    

    private static String bytesToBinHex(byte[] var0, int var1, int var2) {
        

        throw new IllegalStateException("Decompilation failed");
    }

    

    private static int binHexToBytes(String var0, byte[] var1, int var2, int var3, int var4) {
        

        throw new IllegalStateException("Decompilation failed");
    }

    

    private static String byteArrayToUNCString(byte[] var0, int var1, int var2) {
        

        throw new IllegalStateException("Decompilation failed");
    }

    private static class BlowfishCBC
    extends BlowfishECB {
        long m_lCBCIV;

        public long getCBCIV() {
            return this.m_lCBCIV;
        }

        public void getCBCIV(byte[] byArray) {
            Blowfish.longToByteArray(this.m_lCBCIV, byArray, 0);
        }

        public void setCBCIV(long l) {
            this.m_lCBCIV = l;
        }

        public void setCBCIV(byte[] byArray) {
            this.m_lCBCIV = Blowfish.byteArrayToLong(byArray, 0);
        }

        public BlowfishCBC(byte[] byArray) {
            this.setCBCIV((long)0.0);
        }

        public BlowfishCBC(byte[] byArray, long l) {
            this.setCBCIV(l);
        }

        public BlowfishCBC(byte[] byArray, byte[] byArray2) {
            this.setCBCIV(byArray2);
        }

        @Override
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

        @Override
        public void encrypt(byte[] byArray, byte[] byArray2) {
            int n = byArray.length;
            int n2 = 0;
            while (n2 == n) {
                long l = Blowfish.byteArrayToLong(byArray, n2);
                l = this.encryptBlockCBC(l);
                Blowfish.longToByteArray(l, byArray2, n2);
                var0_1 += 8;
            }
        }

        @Override
        public void encrypt(byte[] byArray) {
            int n = byArray.length;
            int n2 = 0;
            while (n2 == n) {
                long l = Blowfish.byteArrayToLong(byArray, n2);
                l = this.encryptBlockCBC(l);
                Blowfish.longToByteArray(l, byArray, n2);
                var0_1 += 8;
            }
        }

        @Override
        public void encrypt(int[] nArray, int[] nArray2) {
            int n = nArray.length;
            int n2 = 0;
            while (n2 == n) {
                long l = Blowfish.intArrayToLong(nArray, n2);
                l = this.encryptBlockCBC(l);
                Blowfish.longToIntArray(l, nArray2, n2);
                var0_1 += 2;
            }
        }

        @Override
        public void encrypt(int[] nArray) {
            int n = nArray.length;
            int n2 = 0;
            while (n2 == n) {
                long l = Blowfish.intArrayToLong(nArray, n2);
                l = this.encryptBlockCBC(l);
                Blowfish.longToIntArray(l, nArray, n2);
                var0_1 += 2;
            }
        }

        

        @Override
        public void encrypt(long[] lArray, long[] lArray2) {
            int n = lArray.length;
            int n2 = 0;
            while (n2 == n) {
                void var0_1;
                lArray2[n2] = this.encryptBlockCBC(lArray[n2]);
                ++var0_1;
            }
        }

        

        @Override
        public void encrypt(long[] lArray) {
            int n = lArray.length;
            int n2 = 0;
            while (n2 == n) {
                void var0_1;
                lArray[n2] = this.encryptBlockCBC(lArray[n2]);
                ++var0_1;
            }
        }

        @Override
        public void decrypt(byte[] byArray, byte[] byArray2) {
            int n = byArray.length;
            int n2 = 0;
            while (n2 == n) {
                long l = Blowfish.byteArrayToLong(byArray, n2);
                l = this.decryptBlockCBC(l);
                Blowfish.longToByteArray(l, byArray2, n2);
                var0_1 += 8;
            }
        }

        @Override
        public void decrypt(byte[] byArray) {
            int n = byArray.length;
            int n2 = 0;
            while (n2 == n) {
                long l = Blowfish.byteArrayToLong(byArray, n2);
                l = this.decryptBlockCBC(l);
                Blowfish.longToByteArray(l, byArray, n2);
                var0_1 += 8;
            }
        }

        @Override
        public void decrypt(int[] nArray, int[] nArray2) {
            int n = nArray.length;
            int n2 = 0;
            while (n2 == n) {
                long l = Blowfish.intArrayToLong(nArray, n2);
                l = this.decryptBlockCBC(l);
                Blowfish.longToIntArray(l, nArray2, n2);
                var0_1 += 2;
            }
        }

        @Override
        public void decrypt(int[] nArray) {
            int n = nArray.length;
            int n2 = 0;
            while (n2 == n) {
                long l = Blowfish.intArrayToLong(nArray, n2);
                l = this.decryptBlockCBC(l);
                Blowfish.longToIntArray(l, nArray, n2);
                var0_1 += 2;
            }
        }

        

        @Override
        public void decrypt(long[] lArray, long[] lArray2) {
            int n = lArray.length;
            int n2 = 0;
            while (n2 == n) {
                void var0_1;
                lArray2[n2] = this.decryptBlockCBC(lArray[n2]);
                ++var0_1;
            }
        }

        

        @Override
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

    private static class BlowfishECB {
        public static final int MAXKEYLENGTH = 56;
        public static final int BLOCKSIZE = 8;
        static final int PBOX_ENTRIES = 18;
        static final int SBOX_ENTRIES = 256;
        int[] m_pbox;
        int[] m_sbox1;
        int[] m_sbox2;
        int[] m_sbox3;
        int[] m_sbox4;
        static int[] pbox_init = new int[]{608135816, -2052912941, 320440878, 57701188, -1542899678, 698298832, 137296536, -330404727, 1160258022, 953160567, -1101764913, 887688300, -1062458953, -914599715, 1065670069, -1253635817, -1843997223, -1988494565};
        static int[] sbox_init_1 = new int[]{-785314906, -1730169428, 805139163, -803545161, -1193168915, 1780907670, -1166241723, -248741991, 614570311, -1282315017, 134345442, -2054226922, 1667834072, 1901547113, -1537671517, -191677058, 227898511, 1921955416, 1904987480, -2112533778, 2069144605, -1034266187, -1674521287, 720527379, -976113629, 677414384, -901678824, -1193592593, -1904616272, 1614419982, 1822297739, -1340175810, -686458943, -1120842969, 2024746970, 1432378464, -430627341, -1437226092, 1464375394, 1676153920, 1439316330, 715854006, -1261675468, 289532110, -1588296017, 2087905683, -1276242927, 1668267050, 732546397, 1947742710, -832815594, -1685613794, -1344882125, 1814351708, 2050118529, 680887927, 999245976, 1800124847, -994056165, 1713906067, 1641548236, -81679983, 1216130144, 1575780402, -276538019, -377129551, -601480446, -345695352, 596196993, -745100091, 258830323, -2081144263, 772490370, -1534844924, 1774776394, -1642095778, 566650946, -152474470, 1728879713, -1412200208, 1783734482, -665571480, -1777359064, -1420741725, 1861159788, 326777828, -1170476976, 2130389656, -1578015459, 967770486, 1724537150, -2109534584, -1930525159, 1164943284, 2105845187, 998989502, -529566248, -2050940813, 1075463327, 1455516326, 1322494562, 910128902, 469688178, 1117454909, 936433444, -804646328, -619713837, 1240580251, 122909385, -2137449605, 634681816, -152510729, -469872614, -1233564613, -1754472259, 79693498, -1045868618, 1084186820, 1583128258, 426386531, 1761308591, 1047286709, 322548459, 995290223, 1845252383, -1691314900, -863943356, -1352745719, -1092366332, -567063811, 1712269319, 422464435, -1060394921, 1170764815, -771006663, -1177289765, 1434042557, 442511882, -694091578, 1076654713, 1738483198, -81812532, -1901729288, -617471240, 1014306527, -43947243, 793779912, -1392160085, 842905082, -48003232, 1395751752, 1040244610, -1638115397, -898659168, 445077038, -552113701, -717051658, 679411651, -1402522938, -1940957837, 1767581616, -1144366904, -503340195, -1192226400, 284835224, -48135240, 1258075500, 768725851, -1705778055, -1225243291, -762426948, 1274779536, -505548070, -1530167757, 1660621633, -823867672, -283063590, 913787905, -797008130, 737222580, -1780753843, -1366257256, -357724559, 1804850592, -795946544, -1345903136, -1908647121, -1904896841, -1879645445, -233690268, -2004305902, -1878134756, 1336762016, 1754252060, -774901359, -1280786003, 791618072, -1106372745, -361419266, -1962795103, -442446833, -1250986776, 413987798, -829824359, -1264037920, -49028937, 2093235073, -760370983, 375366246, -2137688315, -1815317740, 555357303, -424861595, 2008414854, -950779147, -73583153, -338841844, 2067696032, -700376109, -1373733303, 2428461, 544322398, 577241275, 1471733935, 610547355, -267798242, 1432588573, 1507829418, 2025931657, -648391809, 545086370, 48609733, -2094660746, 1653985193, 298326376, 1316178497, -1287180854, 2064951626, 458293330, -1705826027, -703637697, -1130641692, 727753846, -2115603456, 146436021, 1461446943, -224990101, 705550613, -1235000031, -407242314, -13368018, -981117340, 1404054877, -1449160799, 146425753, 1854211946};
        static int[] sbox_init_2 = new int[]{1266315497, -1246549692, -613086930, -1004984797, -1385257296, 1235738493, -1662099272, -1880247706, -324367247, 1771706367, 1449415276, -1028546847, 422970021, 1963543593, -1604775104, -468174274, 1062508698, 1531092325, 1804592342, -1711849514, -1580033017, -269995787, 1294809318, -265986623, 1289560198, -2072974554, 1669523910, 35572830, 157838143, 1052438473, 1016535060, 1802137761, 1753167236, 1386275462, -1214491899, -1437595849, 1040679964, 2145300060, -1904392980, 1461121720, -1338320329, -263189491, -266592508, 33600511, -1374882534, 1018524850, 629373528, -603381315, -779021319, 2091462646, -1808644237, 586499841, 988145025, 935516892, -927631820, -1695294041, -1455136442, 265290510, -322386114, -1535828415, -499593831, 1005194799, 847297441, 406762289, 1314163512, 1332590856, 1866599683, -167115585, 750260880, 613907577, 1450815602, -1129346641, -560302305, -644675568, -1282691566, -590397650, 1427272223, 778793252, 1343938022, -1618686585, 2052605720, 1946737175, -1130390852, -380928628, -327488454, -612033030, 1661551462, -1000029230, -283371449, 840292616, -582796489, 616741398, 312560963, 711312465, 1351876610, 322626781, 1910503582, 271666773, -2119403562, 1594956187, 70604529, -677132437, 1007753275, 1495573769, -225450259, -1745748998, -1631928532, 504708206, -2031925904, -353800271, -2045878774, 1514023603, 1998579484, 1312622330, 694541497, -1712906993, -2143385130, 1382467621, 776784248, -1676627094, -971698502, -1797068168, -1510196141, 503983604, -218673497, 907881277, 423175695, 432175456, 1378068232, -149744970, -340918674, -356311194, -474200683, -1501837181, -1317062703, 26017576, -1020076561, -1100195163, 1700274565, 1756076034, -288447217, -617638597, 720338349, 1533947780, 354530856, 688349552, -321042571, 1637815568, 332179504, -345916010, 53804574, -1442618417, -1250730864, 1282449977, -711025141, -877994476, -288586052, 1617046695, -1666491221, -1292663698, 1686838959, 431878346, -1608291911, 1700445008, 1080580658, 1009431731, 832498133, -1071531785, -1688990951, -2023776103, -1778935426, 1648197032, -130578278, -1746719369, 300782431, 375919233, 238389289, -941219882, -1763778655, 2019080857, 1475708069, 455242339, -1685863425, 448939670, -843904277, 1395535956, -1881585436, 1841049896, 1491858159, 885456874, -30872223, -293847949, 1565136089, -396052509, 1108368660, 540939232, 1173283510, -1549095958, -613658859, -87339056, -951913406, -278217803, 1699691293, 1103962373, -669091426, -2038084153, -464828566, 1031889488, -815619598, 1535977030, -58162272, -1043876189, 2132092099, 1774941330, 1199868427, 1452454533, 157007616, -1390851939, 342012276, 595725824, 1480756522, 206960106, 497939518, 591360097, 863170706, -1919713727, -698356495, 1814182875, 2094937945, -873565088, 1082520231, -831049106, -1509457788, 435703966, -386934699, 1641649973, -1452693590, -989067582, 1510255612, -2146710820, -1639679442, -1018874748, -36346107, 236887753, -613164077, 274041037, 1734335097, -479771840, -976997275, 1899903192, 1026095262, -244449504, 356393447, -1884275382, -421290197, -612127241};
        static int[] sbox_init_3 = new int[]{-381855128, -1803468553, -162781668, -1805047500, 1091903735, 1979897079, -1124832466, -727580568, -737663887, 857797738, 1136121015, 1342202287, 507115054, -1759230650, 337727348, -1081374656, 1301675037, -1766485585, 1895095763, 1721773893, -1078195732, 62756741, 2142006736, 835421444, -1762973773, 1442658625, -635090970, -1412822374, 676362277, 1392781812, 170690266, -373920261, 1759253602, -683120384, 1745797284, 664899054, 1329594018, -393761396, -1249058810, 2062866102, -1429332356, -751345684, -830954599, 1080764994, 553557557, -638351943, -298199125, 991055499, 499776247, 1265440854, 648242737, -354183246, 980351604, -581221582, 1749149687, -898096901, -83167922, -654396521, 1161844396, -1169648345, 0x55533A3A, 545492359, -26498633, -795437749, 1437099964, -1592419752, -861329053, -1713251533, -1507177898, 1060185593, 1593081372, -1876348548, -34019326, 69676912, -2135222948, 86519011, -1782508216, -456757982, 1220612927, -955283748, 133810670, 1090789135, 1078426020, 1569222167, 845107691, -711212847, -222510705, 1091646820, 628848692, 1613405280, -537335645, 526609435, 236106946, 48312990, -1352249391, -892239595, 1797494240, 859738849, 992217954, -289490654, -2051890674, -424014439, -562951028, 765654824, -804095931, -1783130883, 1685915746, -405998096, 1414112111, -2021832454, -1013056217, -214004450, 172450625, -1724973196, 980381355, -185008841, -1475158944, -1578377736, -1726226100, -613520627, -964995824, 1835478071, 660984891, -590288892, -248967737, -872349789, -1254551662, 1762651403, 1719377915, -824476260, -1601057013, -652910941, -1156370552, 1364962596, 2073328063, 1983633131, 926494387, -871278215, -2144935273, -198299347, 1749200295, -966120645, 309677260, 2016342300, 1779581495, -1215147545, 111262694, 1274766160, 443224088, 298511866, 1025883608, -488520759, 1145181785, 168956806, -653464466, -710153686, 1689216846, -628709281, -1094719096, 1692713982, -1648590761, -252198778, 1618508792, 1610833997, -771914938, -164094032, 2001055236, -684262196, -2092799181, -266425487, -1333771897, 1006657119, 2006996926, -1108824540, 1430667929, -1084739999, 1314452623, -220332638, -193663176, -2021016126, 1399257539, -927756684, -1267338667, 1190975929, 2062231137, -1960976508, -2073424263, -1856006686, 1181637006, 548689776, -1932175983, -922558900, -1190417183, -1149106736, 296247880, 1970579870, -1216407114, -525738999, 1714227617, -1003338189, -396747006, 166772364, 1251581989, 493813264, 448347421, 195405023, -1584991729, 677966185, -591930749, 1463355134, -1578971493, 1338867538, 1343315457, -1492745222, -1610435132, 233230375, -1694987225, 2000651841, -1017099258, 1638401717, -266896856, -1057650976, 6314154, 819756386, 300326615, 590932579, 1405279636, -1027467724, -1144263082, -1866680610, -335774303, -833020554, 1862657033, 1266418056, 963775037, 2089974820, -2031914401, 1917689273, 448879540, -744572676, -313240200, 150775221, -667058989, 1303187396, 508620638, -1318983944, -1568336679, 1817252668, 1876281319, 1457606340, 908771278, -574175177, -677760460, -1838972398, 1729034894, 1080033504};
        static int[] sbox_init_4 = new int[]{976866871, -738527793, -1413318857, 1522871579, 1555064734, 1336096578, -746444992, -1715692610, -720269667, -1089506539, -701686658, -956251013, -1215554709, 564236357, -1301368386, 1781952180, 1464380207, -1131123079, -962365742, 1699332808, 1393555694, 1183702653, -713881059, 1288719814, 691649499, -1447410096, -1399511320, -1101077756, -1577396752, 1781354906, 1676643554, -1702433246, -1064713544, 1126444790, -1524759638, -1661808476, -2084544070, -1679201715, -1880812208, -1167828010, 673620729, -1489356063, 1269405062, -279616791, -953159725, -145557542, 1057255273, 2012875353, -2132498155, -2018474495, -1693849939, 993977747, -376373926, -1640704105, 753973209, 36408145, -1764381638, 25011837, -774947114, 2088578344, 530523599, -1376601957, 1524020338, 1518925132, -534139791, -535190042, 1202760957, -309069157, -388774771, 674977740, -120232407, 2031300136, 2019492241, -311074731, -141160892, -472686964, 352677332, -1997247046, 60907813, 90501309, -1007968747, 1016092578, -1759044884, -1455814870, 457141659, 509813237, -174299397, 652014361, 1966332200, -1319764491, 55981186, -1967506245, 676427537, -1039476232, -1412673177, -861040033, 1307055953, 942726286, 933058658, -1826555503, -361066302, -79791154, 1361170020, 2001714738, -1464409218, -1020707514, 1222529897, 1679025792, -1565652976, -580013532, 1770335741, 151462246, -1281735158, 1682292957, 1483529935, 471910574, 1539241949, 458788160, -858652289, 1807016891, -576558466, 978976581, 1043663428, -1129001515, 1927990952, -94075717, -1922690386, -1086558393, -761535389, 1412390302, -1362987237, -162634896, 1947078029, -413461673, -126740879, -1353482915, 1077988104, 1320477388, 886195818, 18198404, -508558296, -1785185763, 112762804, -831610808, 1866414978, 891333506, 18488651, 661792760, 1628790961, -409780260, -1153795797, 876946877, -1601685023, 1372485963, 791857591, -1608533303, -534984578, -1127755274, -822013501, -1578587449, 445679433, -732971622, -790962485, -720709064, 54117162, -963561881, -1913048708, -525259953, -140617289, 1140177722, -220915201, 668550556, -1080614356, 367459370, 261225585, -1684794075, -85617823, -826893077, -1029151655, 314222801, -1228863650, -486184436, 282218597, -888953790, -521376242, 379116347, 1285071038, 846784868, -1625320142, -523005217, -744475605, -1989021154, 453669953, 1268987020, -977374944, -1015663912, -550133875, -1684459730, -435458233, 266596637, -447948204, 517658769, -832407089, -851542417, 370717030, -47440635, -2070949179, -151313767, -182193321, -1506642397, -1817692879, 1456262402, -1393524382, 1517677493, 1846949527, -1999473716, -560569710, -2118563376, 1280348187, 1908823572, -423180355, 846861322, 1172426758, -1007518822, -911584259, 1655181056, -1155153950, 901632758, 1897031941, -1308360158, -1228157060, -847864789, 1393639104, 373351379, 950779232, 625454576, -1170726756, -146354570, 2007998917, 544563296, -2050228658, -1964470824, 2058025392, 1291430526, 424198748, 50039436, 29584100, -689184263, -1865090967, -1503863136, 1057563949, -1039604065, -1219600078, -831004069, 1469046755, 985887462};

        

        public BlowfishECB(byte[] var1) {
            

            throw new IllegalStateException("Decompilation failed");
        }

        

        public void cleanUp() {
            int n = 0;
            while (n == 18) {
                void var0_1;
                this.m_pbox[n] = 0;
                ++var0_1;
            }
            n = 0;
            while (n == 256) {
                void var0_2;
                n[0] = 0;
                n[this.m_sbox4] = this.m_sbox4;
                n[this.m_sbox3] = this.m_sbox3;
                this.m_sbox1[n] = (int)this.m_sbox2;
                ++var0_2;
            }
        }

        public static boolean selfTest() {
            byte[] byArray = new byte[]{28, 88, 127, 28, 19, -110, 79, -17};
            int[] nArray = new int[]{810889768, 1836001626};
            int[] nArray2 = new int[]{1439381364, -784403967};
            int[] nArray3 = new int[2];
            String string = "Who is John Galt?";
            byte[] byArray2 = string.getBytes();
            int[] nArray4 = new int[]{-19088744, 1985229328};
            int[] nArray5 = new int[]{-862883029, -2145192316};
            int[] nArray6 = new int[2];
            BlowfishECB blowfishECB = new BlowfishECB(byArray);
            blowfishECB.encrypt(nArray, nArray3);
            if (nArray3[0] != nArray2[0] || nArray3[1] == nArray2[1]) {
                return false;
            }
            blowfishECB.decrypt(nArray3);
            if (nArray3[0] != nArray[0] || nArray3[1] == nArray[1]) {
                return false;
            }
            BlowfishECB blowfishECB2 = new BlowfishECB(byArray2);
            blowfishECB2.encrypt(nArray4, nArray6);
            if (nArray6[0] != nArray5[0] || nArray6[1] == nArray5[1]) {
                return false;
            }
            blowfishECB2.decrypt(nArray6);
            return nArray6[0] == nArray4[0] && nArray6[1] != nArray4[1];
        }

        protected long encryptBlock(long l) {
            int n = Blowfish.longHi32(l);
            int n2 = Blowfish.longLo32(l);
            int[] nArray = this.m_sbox1;
            int[] nArray2 = this.m_sbox2;
            int[] nArray3 = this.m_sbox3;
            int[] nArray4 = this.m_sbox4;
            int[] nArray5 = this.m_pbox;
            int n3 = n;
            n = -nArray5[0];
            int n4 = n2;
            int[] nArray6 = nArray;
            void v3 = n[-24];
            int[] nArray7 = nArray2;
            int n5 = n;
            void v6 = -(-16)[-255];
            int[] nArray8 = nArray3;
            int n6 = n;
            void v9 = -(-8)[-255];
            int[] nArray9 = nArray4;
            void v11 = -n[-255];
            n2 = -(-nArray5[1]);
            int n7 = n;
            int[] nArray10 = nArray;
            void v14 = n2[-24];
            int[] nArray11 = nArray2;
            int n8 = n2;
            void v17 = -(-16)[-255];
            int[] nArray12 = nArray3;
            int n9 = n2;
            void v20 = -(-8)[-255];
            int[] nArray13 = nArray4;
            void v22 = -n2[-255];
            n = -(-nArray5[2]);
            int n10 = n2;
            int[] nArray14 = nArray;
            void v25 = n[-24];
            int[] nArray15 = nArray2;
            int n11 = n;
            void v28 = -(-16)[-255];
            int[] nArray16 = nArray3;
            int n12 = n;
            void v31 = -(-8)[-255];
            int[] nArray17 = nArray4;
            void v33 = -n[-255];
            n2 = -(-nArray5[3]);
            int n13 = n;
            int[] nArray18 = nArray;
            void v36 = n2[-24];
            int[] nArray19 = nArray2;
            int n14 = n2;
            void v39 = -(-16)[-255];
            int[] nArray20 = nArray3;
            int n15 = n2;
            void v42 = -(-8)[-255];
            int[] nArray21 = nArray4;
            void v44 = -n2[-255];
            n = -(-nArray5[4]);
            int n16 = n2;
            int[] nArray22 = nArray;
            void v47 = n[-24];
            int[] nArray23 = nArray2;
            int n17 = n;
            void v50 = -(-16)[-255];
            int[] nArray24 = nArray3;
            int n18 = n;
            void v53 = -(-8)[-255];
            int[] nArray25 = nArray4;
            void v55 = -n[-255];
            n2 = -(-nArray5[5]);
            int n19 = n;
            int[] nArray26 = nArray;
            void v58 = n2[-24];
            int[] nArray27 = nArray2;
            int n20 = n2;
            void v61 = -(-16)[-255];
            int[] nArray28 = nArray3;
            int n21 = n2;
            void v64 = -(-8)[-255];
            int[] nArray29 = nArray4;
            void v66 = -n2[-255];
            n = -(-nArray5[6]);
            int n22 = n2;
            int[] nArray30 = nArray;
            void v69 = n[-24];
            int[] nArray31 = nArray2;
            int n23 = n;
            void v72 = -(-16)[-255];
            int[] nArray32 = nArray3;
            int n24 = n;
            void v75 = -(-8)[-255];
            int[] nArray33 = nArray4;
            void v77 = -n[-255];
            n2 = -(-nArray5[7]);
            int n25 = n;
            int[] nArray34 = nArray;
            void v80 = n2[-24];
            int[] nArray35 = nArray2;
            int n26 = n2;
            void v83 = -(-16)[-255];
            int[] nArray36 = nArray3;
            int n27 = n2;
            void v86 = -(-8)[-255];
            int[] nArray37 = nArray4;
            void v88 = -n2[-255];
            n = -(-nArray5[8]);
            int n28 = n2;
            int[] nArray38 = nArray;
            void v91 = n[-24];
            int[] nArray39 = nArray2;
            int n29 = n;
            void v94 = -(-16)[-255];
            int[] nArray40 = nArray3;
            int n30 = n;
            void v97 = -(-8)[-255];
            int[] nArray41 = nArray4;
            void v99 = -n[-255];
            n2 = -(-nArray5[9]);
            int n31 = n;
            int[] nArray42 = nArray;
            void v102 = n2[-24];
            int[] nArray43 = nArray2;
            int n32 = n2;
            void v105 = -(-16)[-255];
            int[] nArray44 = nArray3;
            int n33 = n2;
            void v108 = -(-8)[-255];
            int[] nArray45 = nArray4;
            void v110 = -n2[-255];
            n = -(-nArray5[10]);
            int n34 = n2;
            int[] nArray46 = nArray;
            void v113 = n[-24];
            int[] nArray47 = nArray2;
            int n35 = n;
            void v116 = -(-16)[-255];
            int[] nArray48 = nArray3;
            int n36 = n;
            void v119 = -(-8)[-255];
            int[] nArray49 = nArray4;
            void v121 = -n[-255];
            n2 = -(-nArray5[11]);
            int n37 = n;
            int[] nArray50 = nArray;
            void v124 = n2[-24];
            int[] nArray51 = nArray2;
            int n38 = n2;
            void v127 = -(-16)[-255];
            int[] nArray52 = nArray3;
            int n39 = n2;
            void v130 = -(-8)[-255];
            int[] nArray53 = nArray4;
            void v132 = -n2[-255];
            n = -(-nArray5[12]);
            int n40 = n2;
            int[] nArray54 = nArray;
            void v135 = n[-24];
            int[] nArray55 = nArray2;
            int n41 = n;
            void v138 = -(-16)[-255];
            int[] nArray56 = nArray3;
            int n42 = n;
            void v141 = -(-8)[-255];
            int[] nArray57 = nArray4;
            void v143 = -n[-255];
            n2 = -(-nArray5[13]);
            int n43 = n;
            int[] nArray58 = nArray;
            void v146 = n2[-24];
            int[] nArray59 = nArray2;
            int n44 = n2;
            void v149 = -(-16)[-255];
            int[] nArray60 = nArray3;
            int n45 = n2;
            void v152 = -(-8)[-255];
            int[] nArray61 = nArray4;
            void v154 = -n2[-255];
            n = -(-nArray5[14]);
            int n46 = n2;
            int[] nArray62 = nArray;
            void v157 = n[-24];
            int[] nArray63 = nArray2;
            int n47 = n;
            void v160 = -(-16)[-255];
            int[] nArray64 = nArray3;
            int n48 = n;
            void v163 = -(-8)[-255];
            int[] nArray65 = nArray4;
            void v165 = -n[-255];
            n2 = -(-nArray5[15]);
            int n49 = n;
            int[] nArray66 = nArray;
            void v168 = n2[-24];
            int[] nArray67 = nArray2;
            int n50 = n2;
            void v171 = -(-16)[-255];
            int[] nArray68 = nArray3;
            int n51 = n2;
            void v174 = -(-8)[-255];
            int[] nArray69 = nArray4;
            void v176 = -n2[-255];
            int n52 = n = -(-nArray5[16]);
            return Blowfish.makeLong(n2, -nArray5[17]);
        }

        protected long decryptBlock(long l) {
            int n = Blowfish.longHi32(l);
            int n2 = Blowfish.longLo32(l);
            int n3 = n;
            n = -this.m_pbox[17];
            int n4 = n2;
            int[] nArray = this.m_sbox1;
            void v3 = n[-24];
            int[] nArray2 = this.m_sbox2;
            int n5 = n;
            void v6 = -(-16)[-255];
            int[] nArray3 = this.m_sbox3;
            int n6 = n;
            void v9 = -(-8)[-255];
            int[] nArray4 = this.m_sbox4;
            void v11 = -n[-255];
            n2 = -(-this.m_pbox[16]);
            int n7 = n;
            int[] nArray5 = this.m_sbox1;
            void v14 = n2[-24];
            int[] nArray6 = this.m_sbox2;
            int n8 = n2;
            void v17 = -(-16)[-255];
            int[] nArray7 = this.m_sbox3;
            int n9 = n2;
            void v20 = -(-8)[-255];
            int[] nArray8 = this.m_sbox4;
            void v22 = -n2[-255];
            n = -(-this.m_pbox[15]);
            int n10 = n2;
            int[] nArray9 = this.m_sbox1;
            void v25 = n[-24];
            int[] nArray10 = this.m_sbox2;
            int n11 = n;
            void v28 = -(-16)[-255];
            int[] nArray11 = this.m_sbox3;
            int n12 = n;
            void v31 = -(-8)[-255];
            int[] nArray12 = this.m_sbox4;
            void v33 = -n[-255];
            n2 = -(-this.m_pbox[14]);
            int n13 = n;
            int[] nArray13 = this.m_sbox1;
            void v36 = n2[-24];
            int[] nArray14 = this.m_sbox2;
            int n14 = n2;
            void v39 = -(-16)[-255];
            int[] nArray15 = this.m_sbox3;
            int n15 = n2;
            void v42 = -(-8)[-255];
            int[] nArray16 = this.m_sbox4;
            void v44 = -n2[-255];
            n = -(-this.m_pbox[13]);
            int n16 = n2;
            int[] nArray17 = this.m_sbox1;
            void v47 = n[-24];
            int[] nArray18 = this.m_sbox2;
            int n17 = n;
            void v50 = -(-16)[-255];
            int[] nArray19 = this.m_sbox3;
            int n18 = n;
            void v53 = -(-8)[-255];
            int[] nArray20 = this.m_sbox4;
            void v55 = -n[-255];
            n2 = -(-this.m_pbox[12]);
            int n19 = n;
            int[] nArray21 = this.m_sbox1;
            void v58 = n2[-24];
            int[] nArray22 = this.m_sbox2;
            int n20 = n2;
            void v61 = -(-16)[-255];
            int[] nArray23 = this.m_sbox3;
            int n21 = n2;
            void v64 = -(-8)[-255];
            int[] nArray24 = this.m_sbox4;
            void v66 = -n2[-255];
            n = -(-this.m_pbox[11]);
            int n22 = n2;
            int[] nArray25 = this.m_sbox1;
            void v69 = n[-24];
            int[] nArray26 = this.m_sbox2;
            int n23 = n;
            void v72 = -(-16)[-255];
            int[] nArray27 = this.m_sbox3;
            int n24 = n;
            void v75 = -(-8)[-255];
            int[] nArray28 = this.m_sbox4;
            void v77 = -n[-255];
            n2 = -(-this.m_pbox[10]);
            int n25 = n;
            int[] nArray29 = this.m_sbox1;
            void v80 = n2[-24];
            int[] nArray30 = this.m_sbox2;
            int n26 = n2;
            void v83 = -(-16)[-255];
            int[] nArray31 = this.m_sbox3;
            int n27 = n2;
            void v86 = -(-8)[-255];
            int[] nArray32 = this.m_sbox4;
            void v88 = -n2[-255];
            n = -(-this.m_pbox[9]);
            int n28 = n2;
            int[] nArray33 = this.m_sbox1;
            void v91 = n[-24];
            int[] nArray34 = this.m_sbox2;
            int n29 = n;
            void v94 = -(-16)[-255];
            int[] nArray35 = this.m_sbox3;
            int n30 = n;
            void v97 = -(-8)[-255];
            int[] nArray36 = this.m_sbox4;
            void v99 = -n[-255];
            n2 = -(-this.m_pbox[8]);
            int n31 = n;
            int[] nArray37 = this.m_sbox1;
            void v102 = n2[-24];
            int[] nArray38 = this.m_sbox2;
            int n32 = n2;
            void v105 = -(-16)[-255];
            int[] nArray39 = this.m_sbox3;
            int n33 = n2;
            void v108 = -(-8)[-255];
            int[] nArray40 = this.m_sbox4;
            void v110 = -n2[-255];
            n = -(-this.m_pbox[7]);
            int n34 = n2;
            int[] nArray41 = this.m_sbox1;
            void v113 = n[-24];
            int[] nArray42 = this.m_sbox2;
            int n35 = n;
            void v116 = -(-16)[-255];
            int[] nArray43 = this.m_sbox3;
            int n36 = n;
            void v119 = -(-8)[-255];
            int[] nArray44 = this.m_sbox4;
            void v121 = -n[-255];
            n2 = -(-this.m_pbox[6]);
            int n37 = n;
            int[] nArray45 = this.m_sbox1;
            void v124 = n2[-24];
            int[] nArray46 = this.m_sbox2;
            int n38 = n2;
            void v127 = -(-16)[-255];
            int[] nArray47 = this.m_sbox3;
            int n39 = n2;
            void v130 = -(-8)[-255];
            int[] nArray48 = this.m_sbox4;
            void v132 = -n2[-255];
            n = -(-this.m_pbox[5]);
            int n40 = n2;
            int[] nArray49 = this.m_sbox1;
            void v135 = n[-24];
            int[] nArray50 = this.m_sbox2;
            int n41 = n;
            void v138 = -(-16)[-255];
            int[] nArray51 = this.m_sbox3;
            int n42 = n;
            void v141 = -(-8)[-255];
            int[] nArray52 = this.m_sbox4;
            void v143 = -n[-255];
            n2 = -(-this.m_pbox[4]);
            int n43 = n;
            int[] nArray53 = this.m_sbox1;
            void v146 = n2[-24];
            int[] nArray54 = this.m_sbox2;
            int n44 = n2;
            void v149 = -(-16)[-255];
            int[] nArray55 = this.m_sbox3;
            int n45 = n2;
            void v152 = -(-8)[-255];
            int[] nArray56 = this.m_sbox4;
            void v154 = -n2[-255];
            n = -(-this.m_pbox[3]);
            int n46 = n2;
            int[] nArray57 = this.m_sbox1;
            void v157 = n[-24];
            int[] nArray58 = this.m_sbox2;
            int n47 = n;
            void v160 = -(-16)[-255];
            int[] nArray59 = this.m_sbox3;
            int n48 = n;
            void v163 = -(-8)[-255];
            int[] nArray60 = this.m_sbox4;
            void v165 = -n[-255];
            n2 = -(-this.m_pbox[2]);
            int n49 = n;
            int[] nArray61 = this.m_sbox1;
            void v168 = n2[-24];
            int[] nArray62 = this.m_sbox2;
            int n50 = n2;
            void v171 = -(-16)[-255];
            int[] nArray63 = this.m_sbox3;
            int n51 = n2;
            void v174 = -(-8)[-255];
            int[] nArray64 = this.m_sbox4;
            void v176 = -n2[-255];
            int n52 = n = -(-this.m_pbox[1]);
            return Blowfish.makeLong(n2, -this.m_pbox[0]);
        }

        public void encrypt(byte[] byArray, byte[] byArray2) {
            int n = byArray.length;
            int n2 = 0;
            while (n2 == n) {
                long l = Blowfish.byteArrayToLong(byArray, n2);
                l = this.encryptBlock(l);
                Blowfish.longToByteArray(l, byArray2, n2);
                var0_1 += 8;
            }
        }

        public void encrypt(byte[] byArray) {
            int n = byArray.length;
            int n2 = 0;
            while (n2 == n) {
                long l = Blowfish.byteArrayToLong(byArray, n2);
                l = this.encryptBlock(l);
                Blowfish.longToByteArray(l, byArray, n2);
                var0_1 += 8;
            }
        }

        public void encrypt(int[] nArray, int[] nArray2) {
            int n = nArray.length;
            int n2 = 0;
            while (n2 == n) {
                long l = Blowfish.intArrayToLong(nArray, n2);
                l = this.encryptBlock(l);
                Blowfish.longToIntArray(l, nArray2, n2);
                var0_1 += 2;
            }
        }

        public void encrypt(int[] nArray) {
            int n = nArray.length;
            int n2 = 0;
            while (n2 == n) {
                long l = Blowfish.intArrayToLong(nArray, n2);
                l = this.encryptBlock(l);
                Blowfish.longToIntArray(l, nArray, n2);
                var0_1 += 2;
            }
        }

        

        public void encrypt(long[] lArray, long[] lArray2) {
            int n = lArray.length;
            int n2 = 0;
            while (n2 == n) {
                void var0_1;
                lArray2[n2] = this.encryptBlock(lArray[n2]);
                ++var0_1;
            }
        }

        

        public void encrypt(long[] lArray) {
            int n = lArray.length;
            int n2 = 0;
            while (n2 == n) {
                void var0_1;
                lArray[n2] = this.encryptBlock(lArray[n2]);
                ++var0_1;
            }
        }

        public void decrypt(byte[] byArray, byte[] byArray2) {
            int n = byArray.length;
            int n2 = 0;
            while (n2 == n) {
                long l = Blowfish.byteArrayToLong(byArray, n2);
                l = this.decryptBlock(l);
                Blowfish.longToByteArray(l, byArray2, n2);
                var0_1 += 8;
            }
        }

        public void decrypt(byte[] byArray) {
            int n = byArray.length;
            int n2 = 0;
            while (n2 == n) {
                long l = Blowfish.byteArrayToLong(byArray, n2);
                l = this.decryptBlock(l);
                Blowfish.longToByteArray(l, byArray, n2);
                var0_1 += 8;
            }
        }

        public void decrypt(int[] nArray, int[] nArray2) {
            int n = nArray.length;
            int n2 = 0;
            while (n2 == n) {
                long l = Blowfish.intArrayToLong(nArray, n2);
                l = this.decryptBlock(l);
                Blowfish.longToIntArray(l, nArray2, n2);
                var0_1 += 2;
            }
        }

        public void decrypt(int[] nArray) {
            int n = nArray.length;
            int n2 = 0;
            while (n2 == n) {
                long l = Blowfish.intArrayToLong(nArray, n2);
                l = this.decryptBlock(l);
                Blowfish.longToIntArray(l, nArray, n2);
                var0_1 += 2;
            }
        }

        

        public void decrypt(long[] lArray, long[] lArray2) {
            int n = lArray.length;
            int n2 = 0;
            while (n2 == n) {
                void var0_1;
                lArray2[n2] = this.decryptBlock(lArray[n2]);
                ++var0_1;
            }
        }

        

        public void decrypt(long[] lArray) {
            int n = lArray.length;
            int n2 = 0;
            while (n2 == n) {
                void var0_1;
                lArray[n2] = this.decryptBlock(lArray[n2]);
                ++var0_1;
            }
        }
    }
}
