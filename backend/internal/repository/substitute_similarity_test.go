package repository

import (
	"math"
	"testing"
)

const similarityTolerance = 1e-12

func TestManhattanSimilarity(t *testing.T) {
	cases := []struct {
		name string
		a    macroProfile
		b    macroProfile
		want float64
	}{
		{
			name: "identity",
			a:    macroProfile{protein: 40, carbohydrate: 60, fat: 20},
			b:    macroProfile{protein: 40, carbohydrate: 60, fat: 20},
			want: 1,
		},
		{
			name: "integer scale",
			a:    macroProfile{protein: 40, carbohydrate: 60, fat: 20},
			b:    macroProfile{protein: 80, carbohydrate: 120, fat: 40},
			want: 1,
		},
		{
			name: "small redistribution",
			a:    macroProfile{protein: 40, carbohydrate: 60, fat: 20},
			b:    macroProfile{protein: 35, carbohydrate: 65, fat: 20},
			want: 28.0 / 29.0,
		},
		{
			name: "larger redistribution",
			a:    macroProfile{protein: 40, carbohydrate: 60, fat: 20},
			b:    macroProfile{protein: 20, carbohydrate: 80, fat: 20},
			want: 25.0 / 29.0,
		},
		{
			name: "disjoint composition",
			a:    macroProfile{protein: 10, carbohydrate: 0, fat: 0},
			b:    macroProfile{protein: 0, carbohydrate: 10, fat: 0},
			want: 0,
		},
		{
			name: "partial overlap",
			a:    macroProfile{protein: 10, carbohydrate: 0, fat: 0},
			b:    macroProfile{protein: 5, carbohydrate: 5, fat: 0},
			want: 0.5,
		},
		{
			name: "fat energy weighting",
			a:    macroProfile{protein: 9, carbohydrate: 0, fat: 4},
			b:    macroProfile{protein: 18, carbohydrate: 0, fat: 0},
			want: 0.5,
		},
	}
	for _, tc := range cases {
		t.Run(tc.name, func(t *testing.T) {
			got := manhattanSimilarity(tc.a, tc.b)
			if math.Abs(got-tc.want) > similarityTolerance {
				t.Fatalf("manhattanSimilarity(a, b) = %.17g, want %.17g", got, tc.want)
			}
			if got < 0 || got > 1 {
				t.Fatalf("manhattanSimilarity(a, b) = %.17g, want a value in [0, 1]", got)
			}
			if reverse := manhattanSimilarity(tc.b, tc.a); math.Abs(reverse-got) > similarityTolerance {
				t.Fatalf("manhattanSimilarity is asymmetric: %.17g vs %.17g", got, reverse)
			}
		})
	}
}

func TestManhattanSimilarityScaleInvariance(t *testing.T) {
	const tolerance = 1e-12
	base := macroProfile{protein: 12.5, carbohydrate: 7.25, fat: 3.75}
	other := macroProfile{protein: 4, carbohydrate: 18, fat: 6}
	want := manhattanSimilarity(base, other)
	scale := func(profile macroProfile, factor float64) macroProfile {
		return macroProfile{
			protein:      profile.protein * factor,
			carbohydrate: profile.carbohydrate * factor,
			fat:          profile.fat * factor,
		}
	}

	for _, tc := range []struct {
		name string
		a    macroProfile
		b    macroProfile
	}{
		{"scaled first input", scale(base, 1.5), other},
		{"scaled second input", base, scale(other, 1.5)},
		{"non-integer scale on both inputs", scale(base, 1.5), scale(other, 0.25)},
	} {
		t.Run(tc.name, func(t *testing.T) {
			if got := manhattanSimilarity(tc.a, tc.b); math.Abs(got-want) > tolerance {
				t.Fatalf("similarity changed under scaling: %.17g vs %.17g", got, want)
			}
		})
	}
}

func TestManhattanSimilarityRejectsZeroEnergy(t *testing.T) {
	valid := macroProfile{protein: 10, carbohydrate: 0, fat: 0}
	if got := manhattanSimilarity(macroProfile{}, valid); !math.IsNaN(got) {
		t.Fatalf("manhattanSimilarity(zero-energy, valid) = %.17g, want NaN", got)
	}
	if got := manhattanSimilarity(valid, macroProfile{}); !math.IsNaN(got) {
		t.Fatalf("manhattanSimilarity(valid, zero-energy) = %.17g, want NaN", got)
	}
}

func TestProjectSimilarityPercent(t *testing.T) {
	cases := []struct {
		name       string
		similarity float64
		want       int32
	}{
		{"zero", 0, 0},
		{"one", 1, 100},
		{"small redistribution", 28.0 / 29.0, 97},
		{"half-up boundary", 0.125, 13},
		{"below half", 0.124, 12},
	}
	for _, tc := range cases {
		t.Run(tc.name, func(t *testing.T) {
			if got := projectSimilarityPercent(tc.similarity); got != tc.want {
				t.Fatalf("projectSimilarityPercent(%.17g) = %d, want %d", tc.similarity, got, tc.want)
			}
		})
	}
}
