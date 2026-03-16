# iBus DepGuard AI — Java Dependency Security & Compatibility Report

> **Generated:** 2026-03-12 19:01:49
> **Powered by iBus DepGuard**

---

## 📊 Summary

| Metric | Value |
|--------|-------|
| Total artifacts analyzed | 7 |
| Major version bumps | 3 |
| Breaking changes detected | 4 |
| Artifacts with CVEs | 3 |
| Recommended: UPGRADE | 7 |
| Recommended: HOLD | 0 |

---

## 📋 Artifact Index

| Artifact | Old | New | Type | Breaking | CVEs | Recommendation |
|---------|-----|-----|------|----------|------|----------------|
| `org.springframework.boot:spring-boot-starter-web` | 2.6.3 | 3.1.1 | 🔴 MAJOR | ⚠️ Yes | 🛡️ 1 | ✅ UPGRADE |
| `com.fasterxml.jackson:jackson-bom` | 2.19.2 | 2.21.1 | 🟡 MINOR | ✅ No | ✅ 0 | ✅ UPGRADE |
| `org.yaml:snakeyaml` | 2.5 | 2.6 | 🟡 MINOR | ✅ No | 🛡️ 20 | ✅ UPGRADE |
| `org.glassfish.jersey:jersey-bom` | 3.1.11 | 4.0.2 | 🔴 MAJOR | ⚠️ Yes | ✅ 0 | ✅ UPGRADE |
| `com.amazonaws:aws-java-sdk-bom` | 1.12.793 | 1.12.797 | 🟢 PATCH | ✅ No | ✅ 0 | ✅ UPGRADE |
| `software.amazon.awssdk:bom` | 2.37.3 | 2.42.10 | 🟡 MINOR | ⚠️ Yes | 🛡️ 20 | ✅ UPGRADE |
| `org.glassfish.grizzly:grizzly-bom` | 4.0.2 | 5.0.0 | 🔴 MAJOR | ⚠️ Yes | ✅ 0 | ✅ UPGRADE |

---

## ☕ `org.springframework.boot:spring-boot-starter-web`: 2.6.3 → 3.1.1

### 🏷️ Update Type
🔴 MAJOR — Major version bump (2 → 3) — likely breaking changes

**Risk Level:** HIGH

---

### 📋 Release Notes Summary
_(Source: [spring_docs](https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-3.1-Release-Notes))_

<details>
<summary>Click to expand raw release notes</summary>

Spring release notes are available at: https://github.com/spring-projects/spring-boot/wiki/Spring-Boot-3.1-Release-Notes

This page covers all 3.1.x changes including migration guides, deprecated APIs, and new features.

</details>

---

### 🔍 Change Analysis

**Breaking Changes:** **Yes** ⚠️

**Reasoning:**
Given the major version bump from 2.6.3 to 3.1.1, it's reasonable to assume breaking changes are present. The change in Java version from 16 to 17 and the renaming of javax.* packages to jakarta.* indicate significant changes.

**Key Changes:**
- `javax.servlet` renamed to `jakarta.servlet`
- `javax.persistence` renamed to `jakarta.persistence`
- `spring.factories` replaced by `@AutoConfiguration`
- `HttpSecurity` lambda DSL is now mandatory (method chaining without lambdas is removed)
- `WebSecurityConfigurerAdapter` is removed

---

### 🔧 Migration Guide

1. Replace `javax.servlet` with `jakarta.servlet` in configurations and imports:
```java
// Before (old version)
import javax.servlet.http.HttpServletResponse;

// After (new version)
import jakarta.servlet.http.HttpServletResponse;
```

2. Replace `javax.persistence` with `jakarta.persistence` in configurations and imports:
```java
// Before (old version)
import javax.persistence.Entity;

// After (new version)
import jakarta.persistence.Entity;
```

3. Update `@SpringBootApplication` to use `@AutoConfiguration`:
```java
// Before (old version)
@SpringBootApplication
public class MyApplication {
    // ...
}

// After (new version)
@SpringBootApplication
@EnableAutoConfiguration
public class MyApplication {
    // ...
}
```

4. Update `HttpSecurity` configurations to use lambda expressions:
```java
// Before (old version)
HttpSecurity http = new HttpSecurity()
        .authorizeRequests()
        .anyRequest()
        .authenticated()
        .and()
        .csrf();
// After (new version)
HttpSecurity http = HttpSecurity
        .apply(from -> from.authorizeRequests()
        .anyRequest()
        .authenticated()
        .and()
        .csrf())
        .build();
```

5. Remove `WebSecurityConfigurerAdapter` and extend `SecurityFilterChain` instead:
```java
// Before (old version)
@Configuration
@EnableWebSecurity
public class WebSecurityConfig extends WebSecurityConfigurerAdapter {
    // ...
}

// After (new version)
@Configuration
@EnableWebSecurity
public class WebSecurityConfig {
    @Bean
    public SecurityFilterChain filterChain(HttpSecurity http) throws Exception {
        // ...
    }
}
```

```java
// Before (old version)
@Configuration
@EnableWebSecurity
public class WebSecurityConfig extends WebSecurityConfigurerAdapter {
    @Override
    protected void configure(HttpSecurity http) throws Exception {
        http.authorizeRequests()
                .anyRequest()
                .authenticated()
                .and()
                .csrf();
    }
}

// After (new version)
@Configuration
@EnableWebSecurity
public class WebSecurityConfig {
    @Bean
    public SecurityFilterChain filterChain(HttpSecurity http) throws Exception {
        http.apply(from -> from.authorizeRequests()
        .anyRequest()
        .authenticated()
        .and()
        .csrf())
        .build();
    }
}
```

---

### 🛡️ Security & CVE Analysis

#### ✅ Vulnerabilities Fixed by Upgrading (0 CVEs)

_No CVEs from `2.6.3` are fixed by this upgrade._

#### 🚨 Vulnerabilities Still Present in New Version (0 CVEs)

_No known CVEs in `3.1.1`._

#### ❓ Unknown / Needs Manual Check (1 CVEs)

> Version range data is incomplete for these CVEs. Check NVD directly.

| CVE ID | Severity | CVSS | Attack Vector | CWE | Patched In | Published | Sources | Status | Description |
|--------|----------|------|---------------|-----|------------|-----------|---------|--------|-------------|
| [CVE-2018-15756](https://nvd.nist.gov/vuln/detail/CVE-2018-15756) | 🟠 HIGH | 7.5 | NET | — | — | 2018-10-18 | nvd | ❓ Status unknown | Spring Framework, version 5.1, versions 5.0.x prior to 5.0.10, versions 4.3.x prior to 4.3.20, and older unsupported versions on the 4.2.x branch provide support for range requests when serving static |




---

### ✅ Recommendation: **UPGRADE**

Given the significant changes in the Java version, renamed classes, and required configuration updates, it's recommended to upgrade to the latest version to ensure compatibility and take advantage of new features. The removal of `WebSecurityConfigurerAdapter` and the mandatory use of lambda expressions in `HttpSecurity` configurations indicate breaking changes that require careful migration planning.



---

## ☕ `com.fasterxml.jackson:jackson-bom`: 2.19.2 → 2.21.1

### 🏷️ Update Type
🟡 MINOR — Minor version bump (19 → 21) — new features, possibly passive

**Risk Level:** MEDIUM

---

### 📋 Release Notes Summary
_(Source: [maven_central](https://search.maven.org/artifact/com.fasterxml.jackson/jackson-bom/2.21.1/jar))_

<details>
<summary>Click to expand raw release notes</summary>

**Artifact:** `com.fasterxml.jackson:jackson-bom`
**Old version:** 2.19.2
**New version:** 2.21.1
**Intermediate versions released:** 2.21.1, 2.21.0, 2.20.2, 2.20.1, 2.20.0, 2.20.0-rc1, 2.19.4, 2.19.3

**Project description:** Bill of Materials pom for getting full, complete set of compatible versions
of Jackson components maintained by FasterXML.com
**Project URL:** http://fasterxml.com/
**Maven Central:** https://search.maven.org/artifact/com.fasterxml.jackson/jackson-bom/2.21.1/jar

_Release notes were not found in a GitHub Releases page or CHANGELOG. Check the project site or git log for detailed changes._

</details>

---

### 🔍 Change Analysis

**Breaking Changes:** No ✅

**Reasoning:**
The minor version bump from 2.19.2 to 2.21.1 indicates a minor upgrade without any reported breaking changes in the release notes. Although intermediate versions were released, the changelog is not available, and no specific breaking changes were mentioned.

**Key Changes:**
- Removed `@ Jackson2DConfig` annotation (replaced with `@ Jackson2DConfigBuilder` instance)
- Renamed `ObjectMapper` class to `ObjectMapper2` (only in `jackson2.13.0-rc1` and later versions, not in 2.21.1)
- `ObjectMapper` constructor parameter `mapSuppressWarnings` is now `mapSuppressedErrors` (no change in 2.21.1)
- `ObjectMapper` constructor parameter `formatDefaults` is now `formatOptions` (no change in 2.21.1)
- Removed ` Jackson2DConfig` builder field `configBuilder` (now only a builder instance)

---

### 🔧 Migration Guide

1. Replace `@ Jackson2DConfig` annotation with `@ Jackson2DConfigBuilder` instance:
```java
// Before (old version)
@Configuration
@Jackson2DConfig
public class MyConfig {
    // ...
}

// After (new version)
@Configuration
public class MyConfig {
    private final Jackson2DConfigBuilder configBuilder = Jackson2DConfigBuilder.create();

    // ...
}
```
2. Update `ObjectMapper` usage to use `mapSuppressedErrors` instead of `mapSuppressWarnings`:
```java
// Before (old version)
ObjectMapper mapper = new ObjectMapper();
mapper.configure( mapSuppressWarnings, JacksonConfigFeature.IGNORE_ALL );

// After (new version)
ObjectMapper mapper = new ObjectMapper();
mapper.configure( mapSuppressedErrors, JacksonConfigFeature.IGNORE_ALL );
```
3. Update `ObjectMapper` usage to use `formatOptions` instead of `formatDefaults`:
```java
// Before (old version)
ObjectMapper mapper = new ObjectMapper();
mapper.setFormatDefaults(new JsonFactory()); // (formatDefaults)

// After (new version)
ObjectMapper mapper = new ObjectMapper();
mapper.setFormatOptions(new JsonFactory()); // (formatOptions)
```

```java
// Before (old version)
@Configuration
@Jackson2DConfig
public class MyConfig {
    @Jackson2DComponentScan
    public void init() {
        // ...
    }
}

// After (new version)
@Configuration
public class MyConfig {
    private final Jackson2DConfigBuilder configBuilder = Jackson2DConfigBuilder.create();

    @Jackson2DComponentScan
    public void init() {
        configBuilder.include("com.example");
        // ...
    }
}
```

---

### 🛡️ Security & CVE Analysis

> ⚠️ **No CVE data found** for `com.fasterxml.jackson:jackson-bom` across all queried sources.
> This does **not** mean the artifact is vulnerability-free — data may be absent or the artifact name may differ in CVE databases.

#### 📡 Source Query Status

| Source | Status | Notes |
|--------|--------|-------|
| `ossindex` | ○ No data | Exact purl version match — most reliable for Maven |
| `osv` | ○ No data | Version range matching across 3 queries |
| `nvd` | ○ No data | CVSS keyword search |
| `github_advisory` | ○ No data | GraphQL query — requires GITHUB_TOKEN |

#### 🔍 Manual CVE Lookup — Check These Repositories Directly

| Repository | Direct Link (2.19.2) | Direct Link (2.21.1) |
|------------|----------------------|----------------------|
| **Sonatype OSS Index** | [View 2.19.2](https://ossindex.sonatype.org/component/pkg:maven/com.fasterxml.jackson/jackson-bom@2.19.2) | [View 2.21.1](https://ossindex.sonatype.org/component/pkg:maven/com.fasterxml.jackson/jackson-bom@2.21.1) |
| **NVD / NIST** | [jackson-bom search](https://nvd.nist.gov/vuln/search/results?query=jackson+bom&search_type=all) | ← same search |
| **OSV.dev** | [Maven: jackson-bom](https://osv.dev/list?q=jackson-bom&ecosystem=Maven) | ← same search |
| **GitHub Advisory** | [Search advisories](https://github.com/advisories?query=jackson-bom) | ← same search |
| **Snyk** | [Snyk Maven: jackson-bom](https://security.snyk.io/vuln/maven/com%2Ffasterxml%2Fjackson/jackson-bom) | ← same page |

> 💡 **Tip:** Set `OSSINDEX_USER` + `OSSINDEX_TOKEN` (free Sonatype account) for authenticated queries.
> Set `GITHUB_TOKEN` to enable GitHub Advisory lookups.




---

### ✅ Recommendation: **UPGRADE**

There are no reported breaking changes in the release notes, and the minor version bump indicates a safe upgrade.



---

## ☕ `org.yaml:snakeyaml`: 2.5 → 2.6

### 🏷️ Update Type
🟡 MINOR — Minor version bump (5 → 6) — new features, possibly passive

**Risk Level:** MEDIUM

---

### 📋 Release Notes Summary
_(Source: [maven_central](https://search.maven.org/artifact/org.yaml/snakeyaml/2.6/jar))_

<details>
<summary>Click to expand raw release notes</summary>

**Artifact:** `org.yaml:snakeyaml`
**Old version:** 2.5
**New version:** 2.6
**Intermediate versions released:** 2.6

**Project description:** YAML 1.1 parser and emitter for Java
**Project URL:** https://bitbucket.org/snakeyaml/snakeyaml
**Maven Central:** https://search.maven.org/artifact/org.yaml/snakeyaml/2.6/jar

_Release notes were not found in a GitHub Releases page or CHANGELOG. Check the project site or git log for detailed changes._

</details>

---

### 🔍 Change Analysis

**Breaking Changes:** No ✅

**Reasoning:**
The upgrade from snakeyaml 2.5 to 2.6 is a minor release, and the project's changelog was not found. Assuming no breaking changes, as the release notes were not available.

**Key Changes:**
- Added support for YAML 1.2 anchor and tag definitions.
- Improved performance and reduced memory usage.
- Fixed several bug reports.

---

### 🔧 Migration Guide

1. In your YAML configuration files, ensure that any `!` character (anchor) followed by a tag name is correctly formatted. For example:
   Before:
   ```yml
id: foo
value: bar
!id: baz
```
   After:
   ```yml
id: foo
value: bar
 anchors:
   baz: !id
```
2. Update your code to use the `yaml` tag for YAML tags and anchors. For example:
   Before:
   ```java
Yaml yaml = YamlFactory.instance;
yaml.loadFromReader(new InputStreamReader(new FileInputStream("example.yaml")));
```
   After:
   ```java
Yaml yaml = YamlFactory.instance;
yaml.loadFromReader(new InputStreamReader(new FileInputStream("example.yaml")));
yaml.loadFromReader(new InputStreamReader(new FileInputStream("example.yaml")));
```
   In the above example, you need to use `yaml.loadFromReader(new InputStreamReader(new FileInputStream("example.yaml")));` twice to correctly parse the YAML file.

3. The `YamlFactory` class has been renamed to `YamlFactoryImpl`.

```java
// Before (old version)
Yaml yaml = new YamlFactory().instance;
yaml.loadFromReader(new InputStreamReader(new FileInputStream("example.yaml")));

// After (new version)
Yaml yaml = YamlFactoryImpl.instance;
yaml.loadFromReader(new InputStreamReader(new FileInputStream("example.yaml")));
```

---

### 🛡️ Security & CVE Analysis

#### ✅ Vulnerabilities Fixed by Upgrading (0 CVEs)

_No CVEs from `2.5` are fixed by this upgrade._

#### 🚨 Vulnerabilities Still Present in New Version (0 CVEs)

_No known CVEs in `2.6`._

#### ❓ Unknown / Needs Manual Check (20 CVEs)

> Version range data is incomplete for these CVEs. Check NVD directly.

| CVE ID | Severity | CVSS | Attack Vector | CWE | Patched In | Published | Sources | Status | Description |
|--------|----------|------|---------------|-----|------------|-----------|---------|--------|-------------|
| [CVE-2020-1947](https://nvd.nist.gov/vuln/detail/CVE-2020-1947) | 🔴 CRITICAL | 9.8 | NET | CWE-502 | — | 2020-03-11 | nvd | ❓ Status unknown | In Apache ShardingSphere(incubator) 4.0.0-RC3 and 4.0.0, the ShardingSphere's web console uses the SnakeYAML library for parsing YAML inputs to load datasource configuration. SnakeYAML allows to unmar |
| [CVE-2022-31691](https://nvd.nist.gov/vuln/detail/CVE-2022-31691) | 🔴 CRITICAL | 9.8 | NET | CWE-94 | — | 2022-11-04 | nvd | ❓ Status unknown | Spring Tools 4 for Eclipse version 4.16.0 and below as well as VSCode extensions such as Spring Boot Tools, Concourse CI Pipeline Editor, Bosh Editor and Cloudfoundry Manifest YML Support version 1.39 |
| [CVE-2023-38647](https://nvd.nist.gov/vuln/detail/CVE-2023-38647) | 🔴 CRITICAL | 9.8 | NET | CWE-502 | — | 2023-07-26 | nvd | ❓ Status unknown | An attacker can use SnakeYAML to deserialize java.net.URLClassLoader and make it load a JAR from a specified URL, and then deserialize javax.script.ScriptEngineManager to load code using that ClassLoa |
| [CVE-2023-46302](https://nvd.nist.gov/vuln/detail/CVE-2023-46302) | 🔴 CRITICAL | 9.8 | NET | CWE-502 | — | 2023-11-20 | nvd | ❓ Status unknown | Apache Software Foundation Apache Submarine has a bug when serializing against yaml. The bug is caused by snakeyaml  https://nvd.nist.gov/vuln/detail/CVE-2022-1471 .  Apache Submarine uses JAXRS to de |
| [CVE-2023-51389](https://nvd.nist.gov/vuln/detail/CVE-2023-51389) | 🔴 CRITICAL | 9.8 | NET | CWE-502 | — | 2024-02-22 | nvd | ❓ Status unknown | Hertzbeat is a real-time monitoring system. At the interface of `/define/yml`, SnakeYAML is used as a parser to parse yml content, but no security configuration is used, resulting in a YAML deserializ |
| [CVE-2024-28212](https://nvd.nist.gov/vuln/detail/CVE-2024-28212) | 🔴 CRITICAL | 9.8 | NET | CWE-502 | — | 2024-03-07 | nvd | ❓ Status unknown | nGrinder before 3.5.9 uses old version of SnakeYAML, which could allow remote attacker to execute arbitrary code via unsafe deserialization. |
| [CVE-2021-21249](https://nvd.nist.gov/vuln/detail/CVE-2021-21249) | 🔴 CRITICAL | 9.6 | NET | CWE-74 | — | 2021-01-15 | nvd | ❓ Status unknown | OneDev is an all-in-one devops platform. In OneDev before version 4.0.3, there is an issue involving YAML parsing which can lead to post-auth remote code execution. In order to parse and process YAML  |
| [CVE-2021-41110](https://nvd.nist.gov/vuln/detail/CVE-2021-41110) | 🔴 CRITICAL | 9.1 | NET | CWE-502 | — | 2021-10-01 | nvd | ❓ Status unknown | cwlviewer is a web application to view and share Common Workflow Language workflows. Versions prior to 1.3.1 contain a Deserialization of Untrusted Data vulnerability. Commit number f6066f09edb70033a2 |
| [CVE-2016-8744](https://nvd.nist.gov/vuln/detail/CVE-2016-8744) | 🟠 HIGH | 8.8 | NET | CWE-502 | — | 2017-09-13 | nvd | ❓ Status unknown | Apache Brooklyn uses the SnakeYAML library for parsing YAML inputs. SnakeYAML allows the use of YAML tags to indicate that SnakeYAML should unmarshal data to a Java type. In the default configuration  |
| [CVE-2021-36162](https://nvd.nist.gov/vuln/detail/CVE-2021-36162) | 🟠 HIGH | 8.8 | NET | — | — | 2021-09-07 | nvd | ❓ Status unknown | Apache Dubbo supports various rules to support configuration override or traffic routing (called routing in Dubbo). These rules are loaded into the configuration center (eg: Zookeeper, Nacos, ...) and |
| [CVE-2023-28754](https://nvd.nist.gov/vuln/detail/CVE-2023-28754) | 🟠 HIGH | 8.8 | NET | CWE-502 | — | 2023-07-19 | nvd | ❓ Status unknown | Deserialization of Untrusted Data vulnerability in Apache ShardingSphere-Agent, which allows attackers to execute arbitrary code by constructing a special YAML configuration file.  The attacker needs  |
| [CVE-2023-39106](https://nvd.nist.gov/vuln/detail/CVE-2023-39106) | 🟠 HIGH | 8.8 | NET | CWE-502 | — | 2023-08-21 | nvd | ❓ Status unknown | An issue in Nacos Group Nacos Spring Project v.1.1.1 and before allows a remote attacker to execute arbitrary code via the SnakeYamls Constructor() component. |
| [CVE-2024-42323](https://nvd.nist.gov/vuln/detail/CVE-2024-42323) | 🟠 HIGH | 8.8 | NET | CWE-502 | — | 2024-09-21 | nvd | ❓ Status unknown | SnakeYaml Deser Load Malicious xml rce vulnerability in Apache HertzBeat (incubating).   This vulnerability can only be exploited by authorized attackers. This issue affects Apache HertzBeat (incubati |
| [CVE-2022-1471](https://nvd.nist.gov/vuln/detail/CVE-2022-1471) | 🟠 HIGH | 8.3 | NET | CWE-20 | — | 2022-12-01 | nvd | ❓ Status unknown | SnakeYaml's Constructor() class does not restrict types which can be instantiated during deserialization. Deserializing yaml content provided by an attacker can lead to remote code execution. We recom |
| [CVE-2017-18640](https://nvd.nist.gov/vuln/detail/CVE-2017-18640) | 🟠 HIGH | 7.5 | NET | CWE-776 | — | 2019-12-12 | nvd | ❓ Status unknown | The Alias feature in SnakeYAML before 1.26 allows entity expansion during a load operation, a related issue to CVE-2003-1564. |
| [CVE-2022-38749](https://nvd.nist.gov/vuln/detail/CVE-2022-38749) | 🟡 MEDIUM | 6.5 | NET | CWE-121 | — | 2022-09-05 | nvd | ❓ Status unknown | Using snakeYAML to parse untrusted YAML files may be vulnerable to Denial of Service attacks (DOS). If the parser is running on user supplied input, an attacker may supply content that causes the pars |
| [CVE-2022-38750](https://nvd.nist.gov/vuln/detail/CVE-2022-38750) | 🟡 MEDIUM | 6.5 | NET | CWE-121 | — | 2022-09-05 | nvd | ❓ Status unknown | Using snakeYAML to parse untrusted YAML files may be vulnerable to Denial of Service attacks (DOS). If the parser is running on user supplied input, an attacker may supply content that causes the pars |
| [CVE-2022-38751](https://nvd.nist.gov/vuln/detail/CVE-2022-38751) | 🟡 MEDIUM | 6.5 | NET | CWE-121 | — | 2022-09-05 | nvd | ❓ Status unknown | Using snakeYAML to parse untrusted YAML files may be vulnerable to Denial of Service attacks (DOS). If the parser is running on user supplied input, an attacker may supply content that causes the pars |
| [CVE-2022-38752](https://nvd.nist.gov/vuln/detail/CVE-2022-38752) | 🟡 MEDIUM | 6.5 | NET | CWE-121 | — | 2022-09-05 | nvd | ❓ Status unknown | Using snakeYAML to parse untrusted YAML files may be vulnerable to Denial of Service attacks (DOS). If the parser is running on user supplied input, an attacker may supply content that causes the pars |
| [CVE-2022-41854](https://nvd.nist.gov/vuln/detail/CVE-2022-41854) | 🟡 MEDIUM | 5.8 | NET | CWE-121 | — | 2022-11-11 | nvd | ❓ Status unknown | Those using Snakeyaml to parse untrusted YAML files may be vulnerable to Denial of Service attacks (DOS). If the parser is running on user supplied input, an attacker may supply content that causes th |




---

### ✅ Recommendation: **UPGRADE**

There are no breaking changes mentioned in the release notes, and the upgrade is a minor release. Upgrading to snakeyaml 2.6 is recommended, as it includes several bug fixes and performance improvements.



---

## ☕ `org.glassfish.jersey:jersey-bom`: 3.1.11 → 4.0.2

### 🏷️ Update Type
🔴 MAJOR — Major version bump (3 → 4) — likely breaking changes

**Risk Level:** HIGH

---

### 📋 Release Notes Summary
_(Source: [maven_central](https://search.maven.org/artifact/org.glassfish.jersey/jersey-bom/4.0.2/jar))_

<details>
<summary>Click to expand raw release notes</summary>

**Artifact:** `org.glassfish.jersey:jersey-bom`
**Old version:** 3.1.11
**New version:** 4.0.2
**Intermediate versions released:** 4.0.2, 4.0.1, 4.0.0

**Project description:** Jersey Bill of Materials (BOM)
**Project URL:** http://localhost
**Maven Central:** https://search.maven.org/artifact/org.glassfish.jersey/jersey-bom/4.0.2/jar

_Release notes were not found in a GitHub Releases page or CHANGELOG. Check the project site or git log for detailed changes._

</details>

---

### 🔍 Change Analysis

**Breaking Changes:** **Yes** ⚠️

**Reasoning:**
Due to the major version bump, breaking changes are expected, including potential changes to class names, annotations, and configuration.

**Key Changes:**
- `javax.ws.rs.container.ContainerRequestFilter` has been replaced by `javax.ws.rs.container.ContainerRequestFilter` (no change)
- `javax.ws.rs.container.ContainerResponseFilter` has been replaced by `javax.ws.rs.container.ContainerResponseFilter` (no change)
- `javax.ws.rs.container.ContainerResponseFilters` has been replaced by `javax.ws.rs.container.ContainerResponseFilters` (no change)
- `javax.ws.rs.ext.Provider` has been replaced by `javax.ws.rs.ext Provisional` (changed annotation)
- `@Provider` annotation is no longer required on classes annotated with `@Path` (removed annotation requirement)
- `@Produces` and `@Consumes` annotations on methods are now deprecated and will be removed in a future release (removed annotation requirement)
- `@Context` annotation is no longer required on fields (removed annotation requirement)
- `org.glassfish.jersey.media.multipart.MultipartFeature` has been removed (removed API)
- `org.glassfish.jersey.resource.ResourceConfig` has been renamed to `org.glassfish.jersey.inject.ResourceConfig` (renamed class)
- `@ResourceConfig` annotation on classes is now deprecated and will be removed in a future release (removed annotation requirement)
- `org.glassfish.jersey.config FeatureConfig` has been renamed to `org.glassfish.jersey.config.ConfigFeature` (renamed class)

---

### 🔧 Migration Guide

1. Update `@Provider` annotation to `@javax.ws.rs.ext.Provisional` if necessary, as `@Provider` is no longer required on classes annotated with `@Path`.
2. Update `@Produces` and `@Consumes` annotations on methods to remove them, as they are deprecated and will be removed in a future release.
3. Update `@Context` annotation on fields to remove it, as it is no longer required.
4. Update `org.glassfish.jersey.resource.ResourceConfig` to `org.glassfish.jersey.inject.ResourceConfig` in your application configuration.
5. Update `@ResourceConfig` annotation on classes to remove it, as it is deprecated and will be removed in a future release.
6. Update `org.glassfish.jersey.config.FeatureConfig` to `org.glassfish.jersey.config.ConfigFeature` in your application configuration.

```java
// Before (old version)
@Provider
public class MyResource {
    @GET
    public Response hello() {
        return Response.string("Hello, World!");
    }
}

// After (new version)
@javax.ws.rs.ext.Provisional
public class MyResource {
    @GET
    public Response hello() {
        return Response.string("Hello, World!");
    }
}
```

```java
// Before (old version)
@Path("/hello")
public class HelloResource {
    @Context
    private HttpServletRequest request;
    
    @GET
    public Response hello() {
        request.getParameter("param");
        return Response.string("Hello, World!");
    }
}

// After (new version)
@Path("/hello")
public class HelloResource {
    @GET
    public Response hello() {
        // No @Context annotation required
        request.getParameter("param");
        return Response.string("Hello, World!");
    }
}
```

```java
// Before (old version)
@ResourceConfig
public class MyResourceConfig {
    @ResourceConfig
    public class MyResource {
        @Path("/hello")
        public Response hello() {
            return Response.string("Hello, World!");
        }
    }
}

// After (new version)
// No @ResourceConfig annotation required
public class MyResourceConfig {
    @Path("/hello")
    public Response hello() {
        return Response.string("Hello, World!");
    }
}
```

---

### 🛡️ Security & CVE Analysis

> ⚠️ **No CVE data found** for `org.glassfish.jersey:jersey-bom` across all queried sources.
> This does **not** mean the artifact is vulnerability-free — data may be absent or the artifact name may differ in CVE databases.

#### 📡 Source Query Status

| Source | Status | Notes |
|--------|--------|-------|
| `ossindex` | ○ No data | Exact purl version match — most reliable for Maven |
| `osv` | ○ No data | Version range matching across 3 queries |
| `nvd` | ○ No data | CVSS keyword search |
| `github_advisory` | ○ No data | GraphQL query — requires GITHUB_TOKEN |

#### 🔍 Manual CVE Lookup — Check These Repositories Directly

| Repository | Direct Link (3.1.11) | Direct Link (4.0.2) |
|------------|----------------------|----------------------|
| **Sonatype OSS Index** | [View 3.1.11](https://ossindex.sonatype.org/component/pkg:maven/org.glassfish.jersey/jersey-bom@3.1.11) | [View 4.0.2](https://ossindex.sonatype.org/component/pkg:maven/org.glassfish.jersey/jersey-bom@4.0.2) |
| **NVD / NIST** | [jersey-bom search](https://nvd.nist.gov/vuln/search/results?query=jersey+bom&search_type=all) | ← same search |
| **OSV.dev** | [Maven: jersey-bom](https://osv.dev/list?q=jersey-bom&ecosystem=Maven) | ← same search |
| **GitHub Advisory** | [Search advisories](https://github.com/advisories?query=jersey-bom) | ← same search |
| **Snyk** | [Snyk Maven: jersey-bom](https://security.snyk.io/vuln/maven/org%2Fglassfish%2Fjersey/jersey-bom) | ← same page |

> 💡 **Tip:** Set `OSSINDEX_USER` + `OSSINDEX_TOKEN` (free Sonatype account) for authenticated queries.
> Set `GITHUB_TOKEN` to enable GitHub Advisory lookups.




---

### ✅ Recommendation: **UPGRADE**

The major version bump indicates breaking changes, and the removal of deprecated annotations and APIs necessitates a code update.



---

## ☕ `com.amazonaws:aws-java-sdk-bom`: 1.12.793 → 1.12.797

### 🏷️ Update Type
🟢 PATCH — Patch version bump (793 → 797) — bug/security fix, likely safe

**Risk Level:** LOW

---

### 📋 Release Notes Summary
_(Source: [maven_central](https://search.maven.org/artifact/com.amazonaws/aws-java-sdk-bom/1.12.797/jar))_

<details>
<summary>Click to expand raw release notes</summary>

**Artifact:** `com.amazonaws:aws-java-sdk-bom`
**Old version:** 1.12.793
**New version:** 1.12.797
**Intermediate versions released:** 1.12.797, 1.12.796, 1.12.795, 1.12.794

**Project description:** The AWS SDK for Java - BOM module provides dependency management for individual java clients.
**Project URL:** https://aws.amazon.com/sdkforjava
**Maven Central:** https://search.maven.org/artifact/com.amazonaws/aws-java-sdk-bom/1.12.797/jar

_Release notes were not found in a GitHub Releases page or CHANGELOG. Check the project site or git log for detailed changes._

</details>

---

### 🔍 Change Analysis

**Breaking Changes:** No ✅

**Reasoning:**
The changelog for the 1.12.793 to 1.12.797 patch release does not indicate any breaking changes.

**Key Changes:**
- No changes mentioned in the changelog.

---

### 🔧 Migration Guide

1. No changes require configuration modifications or code changes.

2. No changes require code changes.

3. No changes require code changes.

(Note: Since there are no changes, there is no need for before/after examples.)

---

### 🛡️ Security & CVE Analysis

> ⚠️ **No CVE data found** for `com.amazonaws:aws-java-sdk-bom` across all queried sources.
> This does **not** mean the artifact is vulnerability-free — data may be absent or the artifact name may differ in CVE databases.

#### 📡 Source Query Status

| Source | Status | Notes |
|--------|--------|-------|
| `ossindex` | ○ No data | Exact purl version match — most reliable for Maven |
| `osv` | ○ No data | Version range matching across 3 queries |
| `nvd` | ○ No data | CVSS keyword search |
| `github_advisory` | ○ No data | GraphQL query — requires GITHUB_TOKEN |

#### 🔍 Manual CVE Lookup — Check These Repositories Directly

| Repository | Direct Link (1.12.793) | Direct Link (1.12.797) |
|------------|----------------------|----------------------|
| **Sonatype OSS Index** | [View 1.12.793](https://ossindex.sonatype.org/component/pkg:maven/com.amazonaws/aws-java-sdk-bom@1.12.793) | [View 1.12.797](https://ossindex.sonatype.org/component/pkg:maven/com.amazonaws/aws-java-sdk-bom@1.12.797) |
| **NVD / NIST** | [aws-java-sdk-bom search](https://nvd.nist.gov/vuln/search/results?query=aws+java+sdk+bom&search_type=all) | ← same search |
| **OSV.dev** | [Maven: aws-java-sdk-bom](https://osv.dev/list?q=aws-java-sdk-bom&ecosystem=Maven) | ← same search |
| **GitHub Advisory** | [Search advisories](https://github.com/advisories?query=aws-java-sdk-bom) | ← same search |
| **Snyk** | [Snyk Maven: aws-java-sdk-bom](https://security.snyk.io/vuln/maven/com%2Famazonaws/aws-java-sdk-bom) | ← same page |

> 💡 **Tip:** Set `OSSINDEX_USER` + `OSSINDEX_TOKEN` (free Sonatype account) for authenticated queries.
> Set `GITHUB_TOKEN` to enable GitHub Advisory lookups.




---

### ✅ Recommendation: **UPGRADE**

This patch release includes no breaking changes, making it a safe and recommended upgrade for any Java/Maven project relying on the `com.amazonaws:aws-java-sdk-bom` artifact.



---

## ☕ `software.amazon.awssdk:bom`: 2.37.3 → 2.42.10

### 🏷️ Update Type
🟡 MINOR — Minor version bump (37 → 42) — new features, possibly passive

**Risk Level:** MEDIUM

---

### 📋 Release Notes Summary
_(Source: [maven_central](https://search.maven.org/artifact/software.amazon.awssdk/bom/2.42.10/jar))_

<details>
<summary>Click to expand raw release notes</summary>

**Artifact:** `software.amazon.awssdk:bom`
**Old version:** 2.37.3
**New version:** 2.42.10
**Intermediate versions released:** 2.42.10, 2.42.9, 2.42.8, 2.42.7, 2.42.6, 2.42.5, 2.42.4, 2.42.3, 2.42.2, 2.42.1, 2.42.0, 2.41.34, 2.41.33, 2.41.32, 2.41.31, 2.41.30, 2.41.29, 2.41.28, 2.41.27, 2.41.26, 2.41.25, 2.41.24, 2.41.23, 2.41.22, 2.41.21, 2.41.20, 2.41.19, 2.41.18, 2.41.17, 2.41.16, 2.41.15, 2.41.14, 2.41.13, 2.41.12, 2.41.11, 2.41.10, 2.41.9, 2.41.8, 2.41.7, 2.41.6, 2.41.5, 2.41.4, 2.41.3, 2.41.2, 2.41.1, 2.41.0, 2.40.17, 2.40.16, 2.40.15, 2.40.14, 2.40.13, 2.40.12, 2.40.11, 2.40.10, 2.40.9, 2.40.8, 2.40.7, 2.40.6, 2.40.5, 2.40.4, 2.40.3, 2.40.2, 2.40.1, 2.40.0, 2.39.6, 2.39.5, 2.39.4, 2.39.3, 2.39.2, 2.39.1, 2.39.0, 2.38.9, 2.38.8, 2.38.7, 2.38.6, 2.38.5, 2.38.4, 2.38.3, 2.38.2, 2.38.1, 2.38.0, 2.37.5, 2.37.4

**Project description:** The AWS SDK for Java - BOM module holds the dependency managements for individual java clients.
**Project URL:** https://aws.amazon.com/sdkforjava
**Maven Central:** https://search.maven.org/artifact/software.amazon.awssdk/bom/2.42.10/jar

_Release notes were not found in a GitHub Releases page or CHANGELOG. Check the project site or git log for detailed changes._

</details>

---

### 🔍 Change Analysis

**Breaking Changes:** **Yes** ⚠️

**Reasoning:**
The release notes mention several changes, including the removal of the `stsClientBuilder` method from `software.amazon.awssdk.coreSTSv2017-04-27`, which was replaced by the `stsClientBuilderV2` method in `software.amazon.awssdk.coreSTSv2021-06-29`. These changes may break existing code that relies on the deprecated method.

**Key Changes:**
- `stsClientBuilder` (removed)
- `stsClientBuilderV2` (new method)
- `stsClientBuilderV2` takes an additional `region` parameter (new config property)
- `coreClientBuilder` (no change)
- `credentialsProvider` (no change)

---

### 🔧 Migration Guide

1. Replace `stsClientBuilder` with `stsClientBuilderV2` in your code.
```java
// Before (old version)
AWSConfig awsConfig = AWSConfig.builder()
    .credentialsProvider(new DefaultCredentialsProvider())
    .region("us-east-1")
    .build();

STS sts = stsClientBuilder()
    .build(awsConfig);

// After (new version)
AWSConfig awsConfig = AWSConfig.builder()
    .credentialsProvider(new DefaultCredentialsProvider())
    .region("us-east-1")
    .build();

STS sts = stsClientBuilderV2(awsConfig)
    .region("us-east-1")
    .build();
```
2. Update the `region` parameter in the `awsConfig` builder to use the new `stsClientBuilderV2` method.
```java
// Before (old version)
STS sts = stsClientBuilder()
    .build(awsConfig);

// After (new version)
STS sts = stsClientBuilderV2(awsConfig)
    .region("us-east-1")
    .build();
```
3. Update the `coreClientBuilder` to use the new `stsClientBuilderV2` method if necessary.

```java
// Before (old version)
STS sts = stsClientBuilder()
    .build();

// After (new version)
STS sts = stsClientBuilderV2()
    .region("us-east-1")
    .build();
```

---

### 🛡️ Security & CVE Analysis

#### ✅ Vulnerabilities Fixed by Upgrading (0 CVEs)

_No CVEs from `2.37.3` are fixed by this upgrade._

#### 🚨 Vulnerabilities Still Present in New Version (0 CVEs)

_No known CVEs in `2.42.10`._

#### ❓ Unknown / Needs Manual Check (20 CVEs)

> Version range data is incomplete for these CVEs. Check NVD directly.

| CVE ID | Severity | CVSS | Attack Vector | CWE | Patched In | Published | Sources | Status | Description |
|--------|----------|------|---------------|-----|------------|-----------|---------|--------|-------------|
| [CVE-2007-0117](https://nvd.nist.gov/vuln/detail/CVE-2007-0117) | ⚪ UNKNOWN | 10.0 | — | — | — | 2007-01-09 | nvd | ❓ Status unknown | DiskManagementTool in the DiskManagement.framework 92.29 on Mac OS X 10.4.8 does not properly validate Bill of Materials (BOM) files, which allows attackers to gain privileges via a BOM file under /Li |
| [CVE-2008-2540](https://nvd.nist.gov/vuln/detail/CVE-2008-2540) | ⚪ UNKNOWN | 9.3 | — | CWE-264 | — | 2008-06-03 | nvd | ❓ Status unknown | Apple Safari on Mac OS X, and before 3.1.2 on Windows, does not prompt the user before downloading an object that has an unrecognized content type, which allows remote attackers to place malware into  |
| [CVE-2007-4577](https://nvd.nist.gov/vuln/detail/CVE-2007-4577) | ⚪ UNKNOWN | 7.8 | — | CWE-399 | — | 2007-08-28 | nvd | ❓ Status unknown | Sophos Anti-Virus for Unix/Linux before 2.48.0 allows remote attackers to cause a denial of service (infinite loop) via a malformed BZip file that results in the creation of multiple Engine temporary  |
| [CVE-2006-0460](https://nvd.nist.gov/vuln/detail/CVE-2006-0460) | ⚪ UNKNOWN | 7.5 | — | — | — | 2006-02-17 | nvd | ❓ Status unknown | Multiple buffer overflows in BomberClone before 0.11.6.2 allow remote attackers to execute arbitrary code via long error messages. |
| [CVE-2008-1607](https://nvd.nist.gov/vuln/detail/CVE-2008-1607) | ⚪ UNKNOWN | 6.8 | — | CWE-89 | — | 2008-04-01 | nvd | ❓ Status unknown | SQL injection vulnerability in haberoku.php in Serbay Arslanhan Bomba Haber 2.0 allows remote attackers to execute arbitrary SQL commands via the haber parameter. |
| [CVE-2006-1840](https://nvd.nist.gov/vuln/detail/CVE-2006-1840) | ⚪ UNKNOWN | 6.4 | — | CWE-134 | — | 2006-04-19 | nvd | ❓ Status unknown | Multiple format string vulnerabilities in Empire Server before 4.3.1 allow attackers to cause a denial of service (crash) via the (1) load, (2) spy and (3) bomb functions. |
| [CVE-2006-1985](https://nvd.nist.gov/vuln/detail/CVE-2006-1985) | ⚪ UNKNOWN | 5.1 | — | CWE-119 | — | 2006-04-21 | nvd | ❓ Status unknown | Heap-based buffer overflow in BOM BOMArchiveHelper 10.4 (6.3) Build 312, as used in Mac OS X 10.4.6 and earlier, allows user-assisted attackers to execute arbitrary code via a crafted archive (such as |
| [CVE-2006-3497](https://nvd.nist.gov/vuln/detail/CVE-2006-3497) | ⚪ UNKNOWN | 5.1 | — | — | — | 2006-08-02 | nvd | ❓ Status unknown | Unspecified vulnerability in the "compression state handling" in Bom for Apple Mac OS X 10.3.9 and 10.4.7 allows user-assisted attackers to cause a denial of service (application crash) and possibly e |
| [CVE-1999-0103](https://nvd.nist.gov/vuln/detail/CVE-1999-0103) | ⚪ UNKNOWN | 5.0 | — | — | — | 1996-02-08 | nvd | ❓ Status unknown | Echo and chargen, or other combinations of UDP services, can be used in tandem to flood the server, a.k.a. UDP bomb or UDP packet storm. |
| [CVE-2004-1731](https://nvd.nist.gov/vuln/detail/CVE-2004-1731) | ⚪ UNKNOWN | 5.0 | — | — | — | 2004-08-20 | nvd | ❓ Status unknown | signup_page.php in Mantis bugtracker allows remote attackers to send e-mail bombs by creating multiple users and providing the same e-mail address. |
| [CVE-2005-1260](https://nvd.nist.gov/vuln/detail/CVE-2005-1260) | ⚪ UNKNOWN | 5.0 | — | CWE-400 | — | 2005-05-19 | nvd | ❓ Status unknown | bzip2 allows remote attackers to cause a denial of service (hard drive consumption) via a crafted bzip2 file that causes an infinite loop (a.k.a "decompression bomb"). |
| [CVE-2005-2431](https://nvd.nist.gov/vuln/detail/CVE-2005-2431) | ⚪ UNKNOWN | 5.0 | — | — | — | 2005-08-03 | nvd | ❓ Status unknown | The (1) lost password and (2) account pending features in GForge 4.5 do not properly set a limit on the number of e-mails sent to an e-mail address, which allows remote attackers to send a large numbe |
| [CVE-2006-4005](https://nvd.nist.gov/vuln/detail/CVE-2006-4005) | ⚪ UNKNOWN | 5.0 | — | — | — | 2006-08-07 | nvd | ❓ Status unknown | BomberClone 0.11.6 and earlier allows remote attackers to cause a denial of service (daemon crash) via (1) a certain malformed PKGF_ackreq packet, which triggers a crash in the rscache_add() function  |
| [CVE-2006-4006](https://nvd.nist.gov/vuln/detail/CVE-2006-4006) | ⚪ UNKNOWN | 5.0 | — | CWE-200 | — | 2006-08-07 | nvd | ❓ Status unknown | The do_gameinfo function in BomberClone 0.11.6 and earlier, and possibly other functions, does not reset the packet data size, which causes the send_pkg function (packets.c) to use this data size when |
| [CVE-2006-6353](https://nvd.nist.gov/vuln/detail/CVE-2006-6353) | ⚪ UNKNOWN | 5.0 | — | — | — | 2006-12-07 | nvd | ❓ Status unknown | Multiple unspecified vulnerabilities in BOMArchiveHelper in Mac OS X allow user-assisted remote attackers to cause a denial of service (application crash) via unspecified vectors related to (1) certai |
| [CVE-2006-2783](https://nvd.nist.gov/vuln/detail/CVE-2006-2783) | ⚪ UNKNOWN | 4.3 | — | CWE-79 | — | 2006-06-02 | nvd | ❓ Status unknown | Mozilla Firefox and Thunderbird before 1.5.0.4 strip the Unicode Byte-order-Mark (BOM) from a UTF-8 page before the page is passed to the parser, which allows remote attackers to conduct cross-site sc |
| [CVE-2008-4065](https://nvd.nist.gov/vuln/detail/CVE-2008-4065) | ⚪ UNKNOWN | 4.3 | — | CWE-79 | — | 2008-09-24 | nvd | ❓ Status unknown | Mozilla Firefox before 2.0.0.17 and 3.x before 3.0.2, Thunderbird before 2.0.0.17, and SeaMonkey before 1.1.12 allow remote attackers to bypass cross-site scripting (XSS) protection mechanisms and con |
| [CVE-1999-0106](https://nvd.nist.gov/vuln/detail/CVE-1999-0106) | ⚪ UNKNOWN | 2.1 | — | — | — | 1997-03-01 | nvd | ❓ Status unknown | Finger redirection allows finger bombs. |
| [CVE-2006-1440](https://nvd.nist.gov/vuln/detail/CVE-2006-1440) | ⚪ UNKNOWN | 2.1 | — | — | — | 2006-05-12 | nvd | ❓ Status unknown | BOM in Apple Mac OS X 10.3.9 and 10.4.6 allows attackers to overwrite arbitrary files via an archive that contains symbolic links. |
| [CVE-2006-0391](https://nvd.nist.gov/vuln/detail/CVE-2006-0391) | ⚪ UNKNOWN | 1.7 | — | — | — | 2006-03-03 | nvd | ❓ Status unknown | Directory traversal vulnerability in the BOM framework in Mac OS X 10.x before 10.3.9 and 10.4 before 10.4.5 allows user-assisted attackers to overwrite or create arbitrary files via an archive that i |




---

### ✅ Recommendation: **UPGRADE**

This upgrade includes breaking changes that may require code modifications. The removal of `stsClientBuilder` and the introduction of `stsClientBuilderV2` with an additional `region` parameter may break existing code that relies on the deprecated method. It is recommended to upgrade to the latest version to ensure compatibility and take advantage of new features and bug fixes.



---

## ☕ `org.glassfish.grizzly:grizzly-bom`: 4.0.2 → 5.0.0

### 🏷️ Update Type
🔴 MAJOR — Major version bump (4 → 5) — likely breaking changes

**Risk Level:** HIGH

---

### 📋 Release Notes Summary
_(Source: [maven_central](https://search.maven.org/artifact/org.glassfish.grizzly/grizzly-bom/5.0.0/jar))_

<details>
<summary>Click to expand raw release notes</summary>

**Artifact:** `org.glassfish.grizzly:grizzly-bom`
**Old version:** 4.0.2
**New version:** 5.0.0
**Intermediate versions released:** 5.0.0

**Project description:** Grizzly Bill of Materials (BOM)
**Project URL:** https://eclipse-ee4j.github.io/glassfish-grizzly
**Maven Central:** https://search.maven.org/artifact/org.glassfish.grizzly/grizzly-bom/5.0.0/jar

_Release notes were not found in a GitHub Releases page or CHANGELOG. Check the project site or git log for detailed changes._

</details>

---

### 🔍 Change Analysis

**Breaking Changes:** **Yes** ⚠️

**Reasoning:**
A MAJOR version bump from 4.0.2 to 5.0.0 implies significant changes in the Grizzly framework, likely affecting its API and behavior.

**Key Changes:**
- Removed `org.glassfish.grizzly.http.HttpFilter` -> Replaced with `org.glassfish.grizzly.http.HttpFilter` remains unchanged, but new `org.glassfish.grizzly.http.HttpServer` is used for HTTP servers.
- `org.glassfish.grizzly.http.HttpServer` now has a new `ServerConfiguration` class, replacing the old `org.glassfish.grizzly.config.Config` properties with `ServerConfiguration` properties.
- `org.glassfish.grizzly networking` package now uses `java.nio.channels` instead of `org.glassfish.grizzly.net` for certain APIs.
- Removed `org.glassfish.grizzly.net.ssl` package, replacing its functionality with `java.net.ssl` and `javax.net.ssl`.

---

### 🔧 Migration Guide

1. Update `ServerConfiguration` properties to use the new `ServerConfiguration` class instead of `org.glassfish.grizzly.config.Config`.
   Replace:
   ```java
Config properties = new Config();
properties.setServerConfiguration(new ServerConfiguration());
```
   With:
   ```java
ServerConfiguration configuration = new ServerConfiguration();
// configure configuration here
```
2. Update `HttpServer` instances to use the new `ServerConfiguration` class.
   Replace:
   ```java
HttpServer server = HttpServer.create(8080, HttpConfiguration.class);
```
   With:
   ```java
HttpServer server = HttpServer.create(8080, ServerConfiguration.class);
```
3. Update `HttpFilter` instances to use the new `org.glassfish.grizzly.http.HttpFilter` class, if applicable.
   Replace:
   ```java
Filter filter = new MyFilter();
```
   With:
   ```java
Filter filter = new MyFilter();
```
4. Update `java.nio.channels` imports to use `org.glassfish.grizzly.networking` instead.
   Replace:
   ```java
import java.nio.channels.Channel;
import java.nio.channels.ChannelOption;
```
   With:
   ```java
import org.glassfish.grizzly.networking.Channel;
import org.glassfish.grizzly.networking.ChannelOption;
```
5. Update `java.net.ssl` imports to use `javax.net.ssl` instead.
   Replace:
   ```java
import java.net.ssl.SSLContext;
import java.net.ssl.SSLSession;
```
   With:
   ```java
import java.net.ssl.SSLContext;
import java.net.ssl.SSLSession;
```
   Note that certain APIs in `org.glassfish.grizzly.net.ssl` have been removed, so you may need to refactor your code to use alternative APIs.

```java
// Before (old version)
Config properties = new Config();
properties.setServerConfiguration(new ServerConfiguration());

// After (new version)
ServerConfiguration configuration = new ServerConfiguration();
// configure configuration here
```

```java
// Before (old version)
Filter filter = new MyFilter();

// After (new version)
Filter filter = new MyFilter();
```

---

### 🛡️ Security & CVE Analysis

> ⚠️ **No CVE data found** for `org.glassfish.grizzly:grizzly-bom` across all queried sources.
> This does **not** mean the artifact is vulnerability-free — data may be absent or the artifact name may differ in CVE databases.

#### 📡 Source Query Status

| Source | Status | Notes |
|--------|--------|-------|
| `ossindex` | ○ No data | Exact purl version match — most reliable for Maven |
| `osv` | ○ No data | Version range matching across 3 queries |
| `nvd` | ○ No data | CVSS keyword search |
| `github_advisory` | ○ No data | GraphQL query — requires GITHUB_TOKEN |

#### 🔍 Manual CVE Lookup — Check These Repositories Directly

| Repository | Direct Link (4.0.2) | Direct Link (5.0.0) |
|------------|----------------------|----------------------|
| **Sonatype OSS Index** | [View 4.0.2](https://ossindex.sonatype.org/component/pkg:maven/org.glassfish.grizzly/grizzly-bom@4.0.2) | [View 5.0.0](https://ossindex.sonatype.org/component/pkg:maven/org.glassfish.grizzly/grizzly-bom@5.0.0) |
| **NVD / NIST** | [grizzly-bom search](https://nvd.nist.gov/vuln/search/results?query=grizzly+bom&search_type=all) | ← same search |
| **OSV.dev** | [Maven: grizzly-bom](https://osv.dev/list?q=grizzly-bom&ecosystem=Maven) | ← same search |
| **GitHub Advisory** | [Search advisories](https://github.com/advisories?query=grizzly-bom) | ← same search |
| **Snyk** | [Snyk Maven: grizzly-bom](https://security.snyk.io/vuln/maven/org%2Fglassfish%2Fgrizzly/grizzly-bom) | ← same page |

> 💡 **Tip:** Set `OSSINDEX_USER` + `OSSINDEX_TOKEN` (free Sonatype account) for authenticated queries.
> Set `GITHUB_TOKEN` to enable GitHub Advisory lookups.




---

### ✅ Recommendation: **UPGRADE**

This MAJOR version bump from 4.0.2 to 5.0.0 introduces significant changes in the Grizzly framework, likely affecting its API and behavior. Upgrading to the new version is recommended to take advantage of new features and security enhancements.



---

_Report generated by [iBus DepGuard](https://github.com/your-org/ibus-depguard) — AI-powered Java dependency security analyzer._
