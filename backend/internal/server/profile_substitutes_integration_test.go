package server

import (
	"context"
	"encoding/json"
	"io"
	"net/http"
	"strings"
	"testing"
	"time"

	"obiad/backend/internal/transport"
)

const canonicalProfileBody = `{"macroProfile":{"protein":10,"carbohydrate":30,"fat":10},"pageIndex":0}`

func postProfileSubstitutes(t *testing.T, baseURL string, contentType string, body string) (status int, responseBody string, responseContentType string) {
	t.Helper()
	client := &http.Client{Timeout: 10 * time.Second}
	req, err := http.NewRequest(http.MethodPost, baseURL+"/api/v1/substitutes/search-by-profile", strings.NewReader(body))
	if err != nil {
		t.Fatalf("build POST /api/v1/substitutes/search-by-profile request: %v", err)
	}
	if contentType != "" {
		req.Header.Set("Content-Type", contentType)
	}
	resp, err := client.Do(req)
	if err != nil {
		t.Fatalf("POST /api/v1/substitutes/search-by-profile (body %q): %v", body, err)
	}
	defer func() {
		if err := resp.Body.Close(); err != nil {
			t.Errorf("close profile substitutes response body: %v", err)
		}
	}()
	raw, err := io.ReadAll(resp.Body)
	if err != nil {
		t.Fatalf("read profile substitutes body: %v", err)
	}
	return resp.StatusCode, string(raw), resp.Header.Get("Content-Type")
}

func profileResult(t *testing.T, baseURL string, contentType string, body string) httpResult {
	t.Helper()
	status, responseBody, responseContentType := postProfileSubstitutes(t, baseURL, contentType, body)
	return httpResult{status: status, body: responseBody, contentType: responseContentType}
}

func assertProfileSuccessEnvelope(t *testing.T, status int, body string, contentType string) transport.ProfileSubstituteSearchResponse {
	t.Helper()
	if status != http.StatusOK {
		t.Fatalf("profile search status %d, want 200 (body %s)", status, body)
	}
	if !strings.HasPrefix(contentType, "application/json") {
		t.Fatalf("Content-Type %q, want application/json", contentType)
	}
	var envelope map[string]json.RawMessage
	if err := json.Unmarshal([]byte(body), &envelope); err != nil {
		t.Fatalf("body %q is not valid JSON: %v", body, err)
	}
	assertExactFieldSet(t, envelope, "profile response envelope", "macroProfile", "pageIndex", "totalEligibleCount", "hasMore", "items")
	var profile map[string]json.RawMessage
	if err := json.Unmarshal(envelope["macroProfile"], &profile); err != nil {
		t.Fatalf("macroProfile %q is not a JSON object: %v", envelope["macroProfile"], err)
	}
	assertExactFieldSet(t, profile, "macroProfile", "protein", "carbohydrate", "fat")
	var items []map[string]json.RawMessage
	if err := json.Unmarshal(envelope["items"], &items); err != nil {
		t.Fatalf("items %q is not a JSON array: %v", envelope["items"], err)
	}
	for _, item := range items {
		wantFields := []string{"foodObjectId", "names", "macroProfile", "baseUnit", "similarityPercent"}
		if _, ok := item["imageKey"]; ok {
			wantFields = append(wantFields, "imageKey")
		}
		if _, ok := item["serving"]; ok {
			wantFields = append(wantFields, "serving")
		}
		assertExactFieldSet(t, item, "item", wantFields...)
	}
	var response transport.ProfileSubstituteSearchResponse
	if err := json.Unmarshal([]byte(body), &response); err != nil {
		t.Fatalf("body %q does not match the generated ProfileSubstituteSearchResponse: %v", body, err)
	}
	return response
}

func assertProfilePageIDs(t *testing.T, response transport.ProfileSubstituteSearchResponse, want ...int32) {
	t.Helper()
	if len(response.Items) != len(want) {
		t.Fatalf("page %d has %d items, want %d IDs %v", response.PageIndex, len(response.Items), len(want), want)
	}
	for i, id := range want {
		if response.Items[i].FoodObjectId != id {
			t.Fatalf("page %d item %d has ID %d, want %d", response.PageIndex, i, response.Items[i].FoodObjectId, id)
		}
	}
}

func TestProfileSubstituteSearchHTTPIntegration(t *testing.T) {
	db := newSetupDB(t)
	baseURL, _ := startServer(t, db.RuntimeURL)
	const jsonType = "application/json"

	status, body, contentType := postProfileSubstitutes(t, baseURL, jsonType, canonicalProfileBody)
	page0 := assertProfileSuccessEnvelope(t, status, body, contentType)
	if page0.MacroProfile != (transport.MacroProfile{Protein: 10, Carbohydrate: 30, Fat: 10}) {
		t.Fatalf("echoed macroProfile %+v, want 10/30/10", page0.MacroProfile)
	}
	if page0.PageIndex != 0 || page0.TotalEligibleCount != 38 || !page0.HasMore {
		t.Fatalf("page 0 metadata = index %d, total %d, hasMore %v; want 0, 38, true", page0.PageIndex, page0.TotalEligibleCount, page0.HasMore)
	}
	assertProfilePageIDs(t, page0, 13, 1, 2)
	if page0.Items[0].SimilarityPercent != 100 || page0.Items[1].SimilarityPercent != 100 || page0.Items[2].SimilarityPercent != 96 {
		t.Fatalf("page 0 percentages %d, %d, %d, want 100, 100, 96", page0.Items[0].SimilarityPercent, page0.Items[1].SimilarityPercent, page0.Items[2].SimilarityPercent)
	}

	status, body, contentType = postProfileSubstitutes(t, baseURL, jsonType,
		`{"macroProfile":{"protein":10,"carbohydrate":30,"fat":10},"pageIndex":1}`)
	page1 := assertProfileSuccessEnvelope(t, status, body, contentType)
	if page1.TotalEligibleCount != 38 || !page1.HasMore {
		t.Fatalf("page 1 metadata = total %d, hasMore %v; want 38, true", page1.TotalEligibleCount, page1.HasMore)
	}
	assertProfilePageIDs(t, page1, 29, 3, 26)

	status, body, contentType = postProfileSubstitutes(t, baseURL, jsonType,
		`{"macroProfile":{"protein":10,"carbohydrate":30,"fat":10},"pageIndex":12}`)
	lastPage := assertProfileSuccessEnvelope(t, status, body, contentType)
	if lastPage.TotalEligibleCount != 38 || lastPage.HasMore {
		t.Fatalf("page 12 metadata = total %d, hasMore %v; want 38, false", lastPage.TotalEligibleCount, lastPage.HasMore)
	}
	assertProfilePageIDs(t, lastPage, 19, 23)

	assertError(t, profileResult(t, baseURL, jsonType,
		`{"macroProfile":{"protein":10,"carbohydrate":30,"fat":10},"pageIndex":13}`),
		http.StatusUnprocessableEntity, "PAGE_OUT_OF_RANGE", "pageIndex")
	assertError(t, profileResult(t, baseURL, jsonType,
		`{"macroProfile":{"protein":10,"carbohydrate":30,"fat":10},"pageIndex":-1}`),
		http.StatusUnprocessableEntity, "INVALID_PAGE_INDEX", "pageIndex")

	exactLimit := `{"macroProfile":{"protein":33.3,"carbohydrate":33.3,"fat":33.4},"pageIndex":0}`
	status, body, contentType = postProfileSubstitutes(t, baseURL, jsonType, exactLimit)
	exactPage := assertProfileSuccessEnvelope(t, status, body, contentType)
	if exactPage.TotalEligibleCount != 38 {
		t.Fatalf("exact-100 g profile total %d, want 38", exactPage.TotalEligibleCount)
	}

	zeroMember := `{"macroProfile":{"protein":31,"carbohydrate":0,"fat":3.6},"pageIndex":0}`
	status, body, contentType = postProfileSubstitutes(t, baseURL, jsonType, zeroMember)
	zeroPage := assertProfileSuccessEnvelope(t, status, body, contentType)
	if zeroPage.TotalEligibleCount != 38 {
		t.Fatalf("zero-member profile total %d, want 38", zeroPage.TotalEligibleCount)
	}
	assertProfilePageIDs(t, zeroPage, 5, 23, 11)

	status, body, contentType = postProfileSubstitutes(t, baseURL, jsonType,
		`{"macroProfile":{"protein":10.25,"carbohydrate":30.5,"fat":9.75},"pageIndex":0}`)
	precisePage := assertProfileSuccessEnvelope(t, status, body, contentType)
	if precisePage.MacroProfile != (transport.MacroProfile{Protein: 10.25, Carbohydrate: 30.5, Fat: 9.75}) {
		t.Fatalf("precise profile echo %+v, want 10.25/30.5/9.75", precisePage.MacroProfile)
	}
}

func TestProfileSubstituteSearchContractHTTPIntegration(t *testing.T) {
	db := newSetupDB(t)
	baseURL, _ := startServer(t, db.RuntimeURL)
	const jsonType = "application/json"

	status, body, contentType := postProfileSubstitutes(t, baseURL, jsonType+"; charset=utf-8", canonicalProfileBody)
	assertProfileSuccessEnvelope(t, status, body, contentType)

	reordered := "{\n  \"pageIndex\": 0,\n  \"macroProfile\": {\"fat\": 10, \"carbohydrate\": 30, \"protein\": 10}\n}"
	status, body, contentType = postProfileSubstitutes(t, baseURL, jsonType, reordered)
	assertProfileSuccessEnvelope(t, status, body, contentType)

	for _, contentType := range []string{"", "text/plain", "application/x-www-form-urlencoded", "application/json-patch+json"} {
		assertError(t, profileResult(t, baseURL, contentType, canonicalProfileBody), http.StatusBadRequest, "INVALID_REQUEST", "")
	}

	structuralCases := []struct {
		name string
		body string
	}{
		{"empty body", ""},
		{"whitespace-only body", "   "},
		{"unterminated object", `{"macroProfile":{"protein":10,"carbohydrate":30,"fat":10}`},
		{"null body", "null"},
		{"array body", `[{"macroProfile":{"protein":10,"carbohydrate":30,"fat":10},"pageIndex":0}]`},
		{"trailing text", canonicalProfileBody + " x"},
		{"trailing second object", canonicalProfileBody + canonicalProfileBody},
		{"unknown root key", `{"macroProfile":{"protein":10,"carbohydrate":30,"fat":10},"pageIndex":0,"extra":1}`},
		{"unknown profile key", `{"macroProfile":{"protein":10,"carbohydrate":30,"fat":10,"extra":1},"pageIndex":0}`},
	}
	for _, tc := range structuralCases {
		t.Run("reject "+tc.name, func(t *testing.T) {
			assertError(t, profileResult(t, baseURL, jsonType, tc.body), http.StatusBadRequest, "INVALID_REQUEST", "")
		})
	}

	fieldCases := []struct {
		name  string
		body  string
		field string
	}{
		{"missing macroProfile", `{"pageIndex":0}`, "macroProfile"},
		{"array profile", `{"macroProfile":[10,30,10],"pageIndex":0}`, "macroProfile"},
		{"null profile", `{"macroProfile":null,"pageIndex":0}`, "macroProfile"},
		{"missing protein", `{"macroProfile":{"carbohydrate":30,"fat":10},"pageIndex":0}`, "macroProfile.protein"},
		{"missing carbohydrate", `{"macroProfile":{"protein":10,"fat":10},"pageIndex":0}`, "macroProfile.carbohydrate"},
		{"missing fat", `{"macroProfile":{"protein":10,"carbohydrate":30},"pageIndex":0}`, "macroProfile.fat"},
		{"missing pageIndex", `{"macroProfile":{"protein":10,"carbohydrate":30,"fat":10}}`, "pageIndex"},
		{"duplicate protein", `{"macroProfile":{"protein":10,"protein":11,"carbohydrate":30,"fat":10},"pageIndex":0}`, "macroProfile.protein"},
		{"duplicate pageIndex", `{"macroProfile":{"protein":10,"carbohydrate":30,"fat":10},"pageIndex":0,"pageIndex":1}`, "pageIndex"},
		{"null protein", `{"macroProfile":{"protein":null,"carbohydrate":30,"fat":10},"pageIndex":0}`, "macroProfile.protein"},
		{"null pageIndex", `{"macroProfile":{"protein":10,"carbohydrate":30,"fat":10},"pageIndex":null}`, "pageIndex"},
		{"string protein", `{"macroProfile":{"protein":"10","carbohydrate":30,"fat":10},"pageIndex":0}`, "macroProfile.protein"},
		{"boolean fat", `{"macroProfile":{"protein":10,"carbohydrate":30,"fat":true},"pageIndex":0}`, "macroProfile.fat"},
		{"fractional pageIndex", `{"macroProfile":{"protein":10,"carbohydrate":30,"fat":10},"pageIndex":1.5}`, "pageIndex"},
		{"out-of-int32 pageIndex", `{"macroProfile":{"protein":10,"carbohydrate":30,"fat":10},"pageIndex":2147483648}`, "pageIndex"},
	}
	for _, tc := range fieldCases {
		t.Run("reject "+tc.name, func(t *testing.T) {
			assertError(t, profileResult(t, baseURL, jsonType, tc.body), http.StatusBadRequest, "INVALID_REQUEST", tc.field)
		})
	}

	profileCases := []struct {
		name  string
		body  string
		field string
	}{
		{"negative protein", `{"macroProfile":{"protein":-0.1,"carbohydrate":10,"fat":10},"pageIndex":0}`, "macroProfile.protein"},
		{"negative carbohydrate", `{"macroProfile":{"protein":10,"carbohydrate":-1,"fat":10},"pageIndex":0}`, "macroProfile.carbohydrate"},
		{"negative fat", `{"macroProfile":{"protein":10,"carbohydrate":10,"fat":-1},"pageIndex":0}`, "macroProfile.fat"},
		{"overflowing protein", `{"macroProfile":{"protein":1e400,"carbohydrate":30,"fat":10},"pageIndex":0}`, "macroProfile.protein"},
		{"overflowing fat", `{"macroProfile":{"protein":10,"carbohydrate":30,"fat":-1e400},"pageIndex":0}`, "macroProfile.fat"},
		{"zero sum", `{"macroProfile":{"protein":0,"carbohydrate":0,"fat":0},"pageIndex":0}`, "macroProfileSum"},
		{"over 100 g", `{"macroProfile":{"protein":40,"carbohydrate":40,"fat":30},"pageIndex":0}`, "macroProfileSum"},
	}
	for _, tc := range profileCases {
		t.Run("reject "+tc.name, func(t *testing.T) {
			assertError(t, profileResult(t, baseURL, jsonType, tc.body), http.StatusUnprocessableEntity, "INVALID_MACRO_PROFILE", tc.field)
		})
	}
}

func TestProfileSubstituteSearchFailuresHTTPIntegration(t *testing.T) {
	ctx := context.Background()
	const jsonType = "application/json"

	db := newSetupDB(t)
	baseURL, _ := startServer(t, db.RuntimeURL)
	status, body, contentType := postProfileSubstitutes(t, baseURL, jsonType, canonicalProfileBody)
	assertProfileSuccessEnvelope(t, status, body, contentType)

	padded4096 := canonicalProfileBody + strings.Repeat(" ", maxRequestBodyBytes-len(canonicalProfileBody))
	if len(padded4096) != maxRequestBodyBytes {
		t.Fatalf("padded boundary body length %d, want %d", len(padded4096), maxRequestBodyBytes)
	}
	status, body, contentType = postProfileSubstitutes(t, baseURL, jsonType, padded4096)
	assertProfileSuccessEnvelope(t, status, body, contentType)
	oversized := canonicalProfileBody + strings.Repeat(" ", maxRequestBodyBytes+1-len(canonicalProfileBody))
	assertError(t, profileResult(t, baseURL, jsonType, oversized), http.StatusRequestEntityTooLarge, "REQUEST_BODY_TOO_LARGE", "")

	adminConn := connect(t, adminDatabaseURL())
	if _, err := adminConn.Exec(ctx, "DROP DATABASE "+databaseName(t, db.RuntimeURL)+" WITH (FORCE)"); err != nil {
		t.Fatalf("drop disposable database: %v", err)
	}
	for range 2 {
		assertError(t, profileResult(t, baseURL, jsonType, canonicalProfileBody), http.StatusServiceUnavailable, "CATALOG_UNAVAILABLE", "")
	}

	invariantDB := newSetupDB(t)
	invariantBaseURL, _ := startServer(t, invariantDB.RuntimeURL)
	invariantOwner := connect(t, invariantDB.OwnerURL)
	if _, err := invariantOwner.Exec(ctx, "ALTER TABLE food_objects DROP CONSTRAINT food_objects_macro_profile_not_all_zero"); err != nil {
		t.Fatalf("drop macro profile constraint: %v", err)
	}
	if _, err := invariantOwner.Exec(ctx, `INSERT INTO food_objects (id, names, nutrition_basis, protein, carbohydrate, fat) VALUES (39, '{"en": "Zero", "pl": "Zero"}'::jsonb, 'g', 0, 0, 0)`); err != nil {
		t.Fatalf("insert all-zero Macro Profile fixture row: %v", err)
	}
	assertError(t, profileResult(t, invariantBaseURL, jsonType, canonicalProfileBody), http.StatusInternalServerError, "INTERNAL_ERROR", "")

	lockedDB := newSetupDB(t)
	lockedBaseURL, _ := startServer(t, lockedDB.RuntimeURL)
	lockedOwner := connect(t, lockedDB.OwnerURL)
	if _, err := lockedOwner.Exec(ctx, "BEGIN"); err != nil {
		t.Fatalf("begin lock transaction: %v", err)
	}
	if _, err := lockedOwner.Exec(ctx, "LOCK TABLE food_objects IN ACCESS EXCLUSIVE MODE"); err != nil {
		t.Fatalf("lock food_objects in ACCESS EXCLUSIVE MODE: %v", err)
	}
	t.Cleanup(func() {
		_, _ = lockedOwner.Exec(context.Background(), "ROLLBACK")
	})
	assertError(t, profileResult(t, lockedBaseURL, jsonType, canonicalProfileBody), http.StatusGatewayTimeout, "SEARCH_TIMEOUT", "")
}
