// Mini Project: Matrix Multiplication (Normal + Multithreaded)
// Time Complexity: O(n^3)
// Space Complexity: O(n^2)

class MatrixMultiply {

    // ----------- NORMAL (Single-threaded) MATRIX MULTIPLICATION -----------
    static int[][] multiplyNormal(int[][] A, int[][] B) {
        int r1 = A.length, c1 = A[0].length, c2 = B[0].length;
        int[][] C = new int[r1][c2];

        for (int i = 0; i < r1; i++) {
            for (int j = 0; j < c2; j++) {
                for (int k = 0; k < c1; k++) {
                    C[i][j] += A[i][k] * B[k][j];
                }
            }
        }
        return C;
    }

    // ----------- MULTITHREADED (ONE THREAD PER ROW) -----------
    static class MultiplyRow extends Thread {
        int row;
        int[][] A, B, C;

        MultiplyRow(int row, int[][] A, int[][] B, int[][] C) {
            this.row = row;
            this.A = A;
            this.B = B;
            this.C = C;
        }

        public void run() {
            for (int j = 0; j < B[0].length; j++) {
                for (int k = 0; k < B.length; k++) {
                    C[row][j] += A[row][k] * B[k][j];
                }
            }
        }
    }

    static int[][] multiplyMultiThreaded(int[][] A, int[][] B) throws InterruptedException {
        int r1 = A.length, c2 = B[0].length;
        int[][] C = new int[r1][c2];

        MultiplyRow[] threads = new MultiplyRow[r1];
        for (int i = 0; i < r1; i++) {
            threads[i] = new MultiplyRow(i, A, B, C);
            threads[i].start(); // Start one thread per row
        }

        for (MultiplyRow t : threads) t.join(); // Wait for all threads to finish
        return C;
    }

    // ----------- UTILITY FUNCTION TO PRINT MATRIX -----------
    static void printMatrix(int[][] M) {
        for (int[] row : M) {
            for (int val : row) System.out.print(val + " ");
            System.out.println();
        }
        System.out.println();
    }

    // ----------- MAIN FUNCTION -----------
    public static void main(String[] args) throws InterruptedException {
        int[][] A = {
            {1, 2, 3},
            {4, 5, 6},
            {7, 8, 9}
        };
        int[][] B = {
            {9, 8, 7},
            {6, 5, 4},
            {3, 2, 1}
        };

        // Normal Multiplication
        long start1 = System.currentTimeMillis();
        int[][] C1 = multiplyNormal(A, B);
        long end1 = System.currentTimeMillis();

        System.out.println("Result (Normal Multiplication):");
        printMatrix(C1);
        System.out.println("Time Taken (Single Thread): " + (end1 - start1) + " ms\n");

        // Multithreaded Multiplication
        long start2 = System.currentTimeMillis();
        int[][] C2 = multiplyMultiThreaded(A, B);
        long end2 = System.currentTimeMillis();

        System.out.println("Result (Multithreaded Multiplication):");
        printMatrix(C2);
        System.out.println("Time Taken (Multithreaded): " + (end2 - start2) + " ms");
    }
}
