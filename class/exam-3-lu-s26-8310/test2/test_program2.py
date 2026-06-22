import unittest
from src2 import program2
import numpy as np


class TestProgram2(unittest.TestCase):
    def setUp(self):
        self.x_data = np.array([0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10])
        self.x_data_2 = np.array([0, 1, 2, 3, 4, 5])
        self.x_data_3 = np.array([2,4,6,8,10,12])
        self.__delta = 0.001
        self.poly1 = np.array([  1.  ,  24.75,  86.  , 184.75, 321.  ])
        self.poly2 = np.array([  2. ,  19.5,  62. , 129.5, 222. ])
        self.x = np.linspace(0, 10, num=5)

    def test_generate_x_data_1(self):
        result = np.array(program2.generate_x_data(0, 11, 1))
        for i in range(10):
            self.assertEqual(result[i], self.x_data[i])

    def test_generate_x_data_check_type_array(self):
        result = np.array(program2.generate_x_data(0, 11, 1))
        self.assertIsInstance(result, np.ndarray)

    def test_generate_x_data_exact(self):
        result1 = np.array(program2.generate_x_data(0, 11, 1))
        result2 = np.array(program2.generate_x_data(0, 6, 1))
        result3 = np.array(program2.generate_x_data(2, 14, 2))
        self.assertEqual(len(result1), len(self.x_data))
        self.assertEqual(len(result2), len(self.x_data_2))
        self.assertEqual(len(result3), len(self.x_data_3))
        np.testing.assert_array_almost_equal(result1, self.x_data, decimal=3)
        np.testing.assert_array_almost_equal(result2, self.x_data_2, decimal=3)
        np.testing.assert_array_almost_equal(result3, self.x_data_3, decimal=3)


    def test_trig_two_np_arrays(self):
        result = program2.numpy_trig(self.x_data)
        self.assertIsInstance(result, tuple)
        self.assertIsInstance(result[0], np.ndarray)
        self.assertIsInstance(result[1], np.ndarray)
        self.assertEqual(len(result), 2)

    def test_numpy_trig_1(self):
        result = program2.numpy_trig(self.x_data)
        self.assertEqual(len(result[0]), len(result[1]))
        self.assertEqual(len(result[0]), len(self.x_data))
        self.assertEqual(len(result[1]), len(self.x_data))
        np.testing.assert_almost_equal(result[0], np.sin(self.x_data), decimal=3)

    def test_numpy_trig_2(self):
        result = program2.numpy_trig(self.x_data)
        self.assertEqual(len(result[0]), len(result[1]))
        self.assertEqual(len(result[0]), len(self.x_data))
        self.assertEqual(len(result[1]), len(self.x_data))
        np.testing.assert_almost_equal(result[1], np.cos(self.x_data)**2, decimal=3)

    def test_numpy_trig_3(self):
        result = program2.numpy_trig(self.x_data)
        results2 = program2.numpy_trig(self.x_data_2)
        np.testing.assert_almost_equal(result[0], np.sin(self.x_data), decimal=3)
        np.testing.assert_almost_equal(result[1], np.cos(self.x_data)**2, decimal=3)
        np.testing.assert_almost_equal(results2[0], np.sin(self.x_data_2), decimal=3)
        np.testing.assert_almost_equal(results2[1], np.cos(self.x_data_2)**2, decimal=3)

    def test_fourier_zero_coefficients(self):
        t = np.array([0, 0.5, 1, 1.5, 2])
        a0, a1, b1, a2, b2 = 0, 0, 0, 0, 0
        expected_output = np.zeros(5)
        np.testing.assert_array_almost_equal(program2.fourier_series(t, a0, a1, b1, a2, b2), expected_output)

    def test_fourier_constant_term(self):
        t = np.array([0, 0.25, 0.5, 0.75, 1])
        a0, a1, b1, a2, b2 = 2, 0, 0, 0, 0
        expected_output = np.full(5, 2)
        np.testing.assert_array_almost_equal(program2.fourier_series(t, a0, a1, b1, a2, b2), expected_output)

    def test_fourier_single_cosine_term(self):
        t = np.array([0, 0.25, 0.5, 0.75, 1])
        a0, a1, b1, a2, b2 = 0, 1, 0, 0, 0
        expected_output = np.array([1, 0, -1, 0, 1])
        np.testing.assert_array_almost_equal(program2.fourier_series(t, a0, a1, b1, a2, b2), expected_output)

    def test_fourier_single_sine_term(self):
        t = np.array([0, 0.25, 0.5, 0.75, 1])
        a0, a1, b1, a2, b2 = 0, 0, 1, 0, 0
        expected_output = np.array([0, 1, 0, -1, 0])
        np.testing.assert_array_almost_equal(program2.fourier_series(t, a0, a1, b1, a2, b2), expected_output)

    def test_fourier_all_terms(self):
        t = np.array([0, 0.125, 0.25, 0.375, 0.5])
        a0, a1, b1, a2, b2 = 1, 2, 1, 1, 2
        expected_output = np.array([4, 5.12132, 1, -1.7071, 0])
        np.testing.assert_array_almost_equal(program2.fourier_series(t, a0, a1, b1, a2, b2), expected_output, decimal=4)


if __name__ == '__main__':
    unittest.main()
