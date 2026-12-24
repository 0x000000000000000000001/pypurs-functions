module Test.Main where

import Prelude

import Data.Function (on)
import Data.Function.Uncurried (mkFn2, mkFn3, mkFn4, runFn2, runFn3, runFn4)
import Effect (Effect)
import Test.Assert (assertEqual)

main :: Effect Unit
main = do
  let f2 = mkFn2 \a b -> a + b * 2
  assertEqual { actual: runFn2 f2 3 4, expected: 11 }

  let f3 = mkFn3 \a b c -> a <> "-" <> b <> "-" <> c
  assertEqual { actual: runFn3 f3 "a" "b" "c", expected: "a-b-c" }

  let f4 = mkFn4 \a b c d -> a + b + c + d
  assertEqual { actual: runFn4 f4 1 2 3 4, expected: 10 }

  let cmpLen = compare `on` (\r -> r.n)
  assertEqual { actual: cmpLen { n: 2 } { n: 5 }, expected: LT }
