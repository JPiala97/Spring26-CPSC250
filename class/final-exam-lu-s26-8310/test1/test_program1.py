import unittest
from src1 import program1
import os


class TestProgram1(unittest.TestCase):

    def setUp(self):
        # self.file_path = opj("data", ".csv")
        # with open(self.file_path, "rt") as fin:
        #     reader = c(fin, delimiter=",", lineterminator="\n")
        #     self.data = []
        #     for line in reader:
        #         self.data.append((int(line[0]), line[1], float(line[2]), int(line[3])))
        self.__delta = 0.000001
        self.data1 = ([1.0, 3.0, 5.0], [3.0, 6.0, 8.0], [5, 7, 12], [1, 2, 3], ['x', 'y', 'z', "n"])
        self.fpath = os.path.join("data", "data_final.txt")

    def test_load_text_tuple(self):
        data = program1.load_text(self.fpath)
        self.assertIsInstance(data, tuple)

    def test_load_text_tuple_lists(self):
        data = program1.load_text(self.fpath)
        self.assertIsInstance(data, tuple)
        for my_list in data:
            self.assertIsInstance(my_list, list)

    def test_load_text_exact(self):
        data = program1.load_text(self.fpath)
        x = data[0]
        y = data[1]
        z = data[2]
        n = data[3]
        for i in range(len(data[0])):
            self.assertAlmostEqual(x[i], self.data1[0][i], delta=self.__delta, msg=f"{x[i]} != {self.data1[0][i]}")
            self.assertAlmostEqual(y[i], self.data1[1][i], delta=self.__delta, msg=f"{x[i]} != {self.data1[1][i]}")
            self.assertAlmostEqual(z[i], self.data1[2][i], delta=self.__delta, msg=f"{x[i]} != {self.data1[2][i]}")
            self.assertAlmostEqual(n[i], self.data1[3][i], delta=self.__delta, msg=f"{x[i]} != {self.data1[3][i]}")
            self.assertIs(type(x[i]), float)
            self.assertIs(type(y[i]), float)
            self.assertIs(type(z[i]), int)
            self.assertIs(type(n[i]), int)

    def test_load_text_and_colnames_exact(self):
        data = program1.load_text(self.fpath)
        x = data[0]
        y = data[1]
        z = data[2]
        n = data[3]
        col_names = data[4]
        for i in range(len(data[0])):
            self.assertAlmostEqual(x[i], self.data1[0][i], delta=self.__delta, msg=f"{x[i]} != {self.data1[0][i]}")
            self.assertAlmostEqual(y[i], self.data1[1][i], delta=self.__delta, msg=f"{x[i]} != {self.data1[1][i]}")
            self.assertAlmostEqual(z[i], self.data1[2][i], delta=self.__delta, msg=f"{x[i]} != {self.data1[2][i]}")
            self.assertAlmostEqual(n[i], self.data1[3][i], delta=self.__delta, msg=f"{x[i]} != {self.data1[3][i]}")
            self.assertIs(type(x[i]), float)
            self.assertIs(type(y[i]), float)
            self.assertIs(type(z[i]), int)
            self.assertIs(type(n[i]), int)
            self.assertEqual(col_names[i], self.data1[4][i],  msg=f"{col_names[i]} != {self.data1[4][i]}")


if __name__ == '__main__':
    unittest.main()
