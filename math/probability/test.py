#!/usr/bin/env python3

from poisson import Poisson
from exponential import Exponential
from normal import Normal
from binomial import Binomial

p = Poisson(lambtha=5)
print("Poisson PMF:", p.pmf(9))
print("Poisson CDF:", p.cdf(9))

e = Exponential(lambtha=2)
print("Exponential PDF:", e.pdf(1))
print("Exponential CDF:", e.cdf(1))

n = Normal(mean=70, stddev=10)
print("Normal Z-score:", n.z_score(90))
print("Normal X-value:", n.x_value(2))
print("Normal PDF:", n.pdf(90))
print("Normal CDF:", n.cdf(90))

b = Binomial(n=50, p=0.6)
print("Binomial PMF:", b.pmf(30))
print("Binomial CDF:", b.cdf(30))
