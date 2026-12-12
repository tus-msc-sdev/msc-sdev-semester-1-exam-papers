# Uncovering Threats in Container Systems: A Study on Misconfigured Container Components in the Wild

| File             | [![pdf] Threats in Container Systems][o-link] | [![moodle]][m-link] |
|------------------|-----------------------------------------------|---------------------|
|                  | [![md-png] Page images][i-link]               |                     |
| **Created**      | Dec 21, 2024 - 11:30:05                       |                     |
| **Modification** | Dec 24, 2024 - 06:28:44                       |                     |
|                  |                                               |                     |

<!-- Reusable icon and file link references -->

[md-png]: ../../.icons/md-png-16.png
[moodle]: ../../.icons/moodle-16.png
[pdf]: ../../.icons/pdf-16.png

[m-link]: <https://moodle.midlands.tus.ie/mod/resource/view.php?id=979304>
[o-link]: <../original/078-threats-in-container-systems-m-r979304.pdf>
[i-link]: <../md-png/078-threats-in-container-systems-m-r979304.md>

---

IEEE Access

Multidisciplinary | Rapid Review | Open Access Journal

**Received 30 September 2024, accepted 26 November 2024, date of publication 11 December 2024, date of current version 27 December 2024.**

*Digital Object Identifier 10.1109/ACCESS.2024.3514751*  

Research article

**Uncovering Threats in Container Systems: A Study on Misconfigured Container Components in the Wild**  

Dongmin Choi[^1], Hyunmin Seo[^2], Kwanwoo Kim[^2] [orcId](https://orcid.org/0000-0002-4796-0629), Myoungsung You[^2] [orcId](https://orcid.org/0000-0001-5822-5243), SEUNGWON SHIN[^2] [orcId](https://orcid.org/0000-0002-1077-5606), (Member, IEEE), AND Jinwoo Kim[^3] [orcId](https://orcid.org/0000-0003-1303-8668)

[^1]: Graduate School of Information Security, KAIST, Yuseong-gu, Daejeon 34141, Republic of Korea
[^2]: School of Electrical Engineering, KAIST, Yuseong-gu, Daejeon 34141, Republic of Korea
[^3]: School of Software, Kwangwoon University, Nowon-gu, Seoul 01897, Republic of Korea

Corresponding author: Jinwoo Kim (<jinwookim@kw.ac.kr>)

This work was supported by the Institute of Information and Communications Technology Planning and Evaluation (IITP) under the project ‘‘Development of Ransomware Attack Source Identification and Analysis Technology’’ (No. RS-2022-II220745, 70%), and by the National Research Foundation of Korea (NRF) grant funded by the Korean Government [Ministry of Science and ICT (MSIT)] (No. RS-2024-00457937, 30%).

## ABSTRACT

The increasing popularity of cloud computing has led to a significant rise in the use of container technology. Docker and Kubernetes have emerged as the de facto standards for container orchestration frameworks due to their reliability, flexibility, and ease of operation, supported by scalable, HTTP-based interfaces.Given the critical nature of infrastructure systems, container components within such orchestration frameworks should adhere to strict security levels. However, administrative misconfigurations can introduce serious vulnerabilities, exposing security-critical container components to external networks and allowing adversaries to discover and exploit them as attack vectors. In this paper, we investigate the security threats posed by misconfigured container components (MCC) that are exposed to the Internet. Through an Internet-scale measurement, we identify a total of 1,003,947 MCCs, with the majority operating under default configurations and outdated software versions. Our analysis reveals that renowned institutes, governments, and enterprises that are operating exposed MCCs, suggesting significant security risks. In addition, we conduct a real-world experiment within multi-branch campus network, scanning 150,235 IP addresses to uncover actual vulnerabilities in MCCs. We identify five distinct vulnerabilities that either leak sensitive information or allow remote code execution, demonstrating the real-world feasibility and potential impact of exploiting these misconfigured container components.

## INDEX TERMS

Cloud computing security, network security, internet security.

## I. INTRODUCTION

17  Recent advancements in cloud computing have significantly
17  contributed to the widespread adoption of container tech-
17  nologies. Containers enable the execution of applications
17  in isolated environments, optimizing deployment, scalabil-
17  ity, and management processes. Notably, Docker [\[1\] and](#_page12_x309.71_y408.13)
17  <a name="_page0_x258.18_y645.13"></a>Kubernetes [\[2\] hav](#_page12_x309.71_y426.72)<a name="_page0_x96.87_y657.26"></a>e emerged as industry standards due to
17  their robustness and versatility in orchestrating these envi-
17  ronments [\[3\], ](#_page12_x309.71_y445.31)<a name="_page0_x88.66_y681.34"></a>[\[4\]. Dock](#_page12_x309.71_y472.88)<a name="_page0_x106.55_y681.34"></a>er encapsulates applications within

    The associate editor coordinating the review of this manuscript and approving it for publication was![Image Description](036-threats-in-container-systems-m-r979304/Aspose.Words.09daf9b9-5e48-42df-bb98-806092923703.010.png) Amjad Mehmood[ .](https://orcid.org/0000-0003-3941-4617)

containers, providing customized environments tailored to 26 specific application requirements. Meanwhile, Kubernetes 27 automates the deployment, scaling, and management of 28 containers, substantially reducing operational overhead. 29 Together,thesetechnologiesempowerdevelopersandadmin- 30 istrators to improve productivity and operational efficiency. 31 Effective management and coordination within a container 32 environment require the seamless integration of various con- 33 tainercomponents.InDocker,thisisfacilitatedbytheDocker 34 daemon and Docker API server, while in Kubernetes, the 35 key components include kube-apiserver, kubelet, and etcd. 36 These elements communicate via HTTP-based interfaces 37

2024 The Authors. This work is licensed under a Creative Commons Attribution-NonCommercial-NoDerivatives 4.0 License.

<a name="_page0_x0.00_y782.93"></a>VOLUME 12, 2024 For more information, see https://creativecommons.org/licenses/by-nc-nd/4.0/ 192931


38  (e.g., REST APIs), providing the system with flexibility and
38  scalability[\[5\],](#_page12_x309.71_y491.47)<a name="_page1_x90.67_y75.20"></a>[\[6\],](#_page12_x309.71_y528.00)<a name="_page1_x106.71_y75.20"></a>[\[7\].Although](#_page12_x309.71_y555.56)<a name="_page1_x122.74_y75.20"></a>thisarchitecturestreamlines
38  development and management, its inherent openness can
38  introduce critical security vulnerabilities if not properly
38  secured [\[8\], ](#_page12_x309.71_y583.12)<a name="_page1_x83.34_y111.23"></a>[\[9\]. The](#_page12_x309.71_y601.71)<a name="_page1_x102.58_y111.23"></a> trade-off between ease of use and
38  security highlights the need for robust security strategies and
38  meticulous configuration in containerized environments.

45 Misconfigurations, often resulting from administrative

46  errors or oversight, can lead to severe security breaches
46  within container environments. Core infrastructure com-
46  ponents, such as those in Docker and Kubernetes sys-
46  tems, should be strictly protected from external access.
46  However, misconfigurations can inadvertently expose these
46  components, providing adversaries with direct entry points
46  for intrusion [\[10\]. ](#_page12_x309.71_y620.30)<a name="_page1_x113.21_y230.96"></a>Moreover, critical security controls,
46  including authentication mechanisms and access controls,
46  can be disabled due to configuration errors [\[11\]. ](#_page12_x309.71_y656.57)<a name="_page1_x249.12_y255.04"></a>Such
46  vulnerabilities enable the exfiltration of sensitive informa-
46  tion, such as server versions, credentials, and privileges.
46  Given the simplicity of the HTTP-based interface and
46  its central role in container environments, these breaches
46  can escalate to full compromise of the entire container
46  ecosystem [\[12\], ](#_page12_x309.71_y684.13)resulting in the complete theft of container
46  data and resources. Empirical evidence indicates that a
46  substantial number of container components are misconfig-
46  ured, thereby significantly undermining their overall security
46  posture [\[13\].](#_page13_x48.80_y65.45)

65 In this paper, we define *Misconfigured Container Com-*

66  *ponents (MCCs)* as container components that are exposed
66  to the Internet due to configuration errors. These MCCs
66  render other components within the container system sus-
66  ceptible to various attacks, including information leakage
66  and remote code execution. Adversaries can discover these
66  MCCs in target container systems over the Internet and
66  compromise them to gain unauthorized access to sensitive
66  data or deploy malicious applications [\[14\]. ](#_page13_x48.80_y102.47)Additionally,
66  compromised MCCs can act as stepping stones for further
66  attacks, enabling adversaries to move laterally within the
66  system [\[15\], ](#_page13_x48.80_y130.53)[\[16\], ](#_page13_x48.80_y158.59)[\[17\] ](#_page13_x48.80_y204.32)and compromise other accessible
66  containers.

78 Therefore, identifying and mitigating existing MCCs

79  within containerized environments is of critical importance
79  for security practitioners. To this end, we aim to address the
79  following research questions:

82 • **RQ1**: Are MCCs prevalent in the wild? If so, which 83 container components are most common, and where are 84 they typically found?

85 • **RQ2**: Do MCCs provide adversaries with opportunities 86 to launch attacks? If so, how severe are the associated 87 vulnerabilities?

88  To answer these questions, we conduct a measurement study
88  consisting of two parts: (i) evaluating the prevalence of
88  MCCsonanInternetscale(**RQ1**)and(ii)identifyingsecurity
88  vulnerabilities in these components through real-world case
88  studies (**RQ2**).

First, to demonstrate the prevalence of MCCs in the wild, 93 we conducted a comprehensive survey to assess their global 94 distributionandstatus.Ourfindingsrevealedoveronemillion 95 exposed IP addresses associated with MCCs. We classified 96 these components by analyzing protocol-specific attributes, 97 such as HTTP response headers and content, to accurately 98 identify each MCC. Second, to evaluate the vulnerabilities 99 of MCCs, we conducted a real-world experiment within a 100 campus network to identify active MCCs and assess their 101 security posture. This process involved scanning all 150,235 102 IP addresses within the network and determining whether 103 these MCCs could be feasibly exploited in potential attacks. 104 Our findings indicate that a significant number of MCCs 105 operate with default configurations and outdated software 106 versions, making them susceptible to known threats. Fur- 107 thermore, we identified several well-known organizations 108 deployingMCCs,andsomeofMCCsarealreadyblocklisted, 109 suggesting prior exploitation. In our campus network study, 110 we uncovered five critical vulnerabilities among 57 MCCs 111 and demonstrated the feasibility of two types of attacks: (i) 112 information leakage and (ii) remote code execution. 113

1. CONTRIBUTIONS<a name="_page1_x97.48_y326.94"></a> 114 To the best of our knowledge, this is the first comprehensive 115 investigationintoMCCsconductedatalargescale.Addition- 116 <a name="_page1_x84.59_y374.94"></a>ally, we have successfully quantified the potential risks and 117 malicious exploitation opportunities associated with these 118 components. Our key findings are summarized as follows: 119
- We conducted an extensive investigation and identified 120 containercomponentsexposedduetomisconfigurations 121 across the Internet. A total of 1,003,947 MCCs were 122 discovered, each of which is publicly accessible and 123 presents a potential attack vector. 124
- We revealed that the majority of MCCs operate with 125 <a name="_page1_x217.49_y482.71"></a>default configurations and outdated software versions, 126 creating significant security vulnerabilities and making 127 them particularly susceptible to known threats such as 128 <a name="_page1_x85.34_y518.74"></a><a name="_page1_x109.32_y518.74"></a><a name="_page1_x133.30_y518.74"></a>1-day attacks (***Finding I, II***). 129
- We identified over 1,700 MCCs deployed within orga- 130 nizations with extensive user bases, posing a substantial 131 risktosensitiveinformation(***FindingIII***).Furthermore, 132 over 1,000 of these MCCs have been blocklisted, 133 indicating prior compromise and malicious exploitation 134 (***Finding IV***). 135
- We demonstrated the presence of MCC vulnerabilities 136 in a real-world campus network, identifying 57 MCCs 137 out of 150,235 IP addresses and uncovering five distinct 138 vulnerabilities. Our findings show that it is possible 139 to access sensitive information and compromise these 140 vulnerable container components (***Finding V***). 141

## II. BACKGROUND AND MOTIVATION

142 Containerization and orchestration technologies, such as 143 Docker and Kubernetes, streamline the deployment and 144 management of applications across different environments. 145

VOLUME 12, 2024 192933

D. Choi et al.: Uncovering Threats in Container Systems: A Study on MCC in the Wild ![ref1]![ref2]

VOLUME 12, 2024 

146  Docker is a platform that leverages containerization tech-
146  <a name="_page2_x297.08_y55.10"></a>nology to encapsulate an application and its dependencies
146  within a Docker container, ensuring consistent operation
146  across different computing environments [\[1\]. K](#_page12_x309.71_y408.13)ubernetes,
146  an open-source container orchestration tool, facilitates the
146  management of containerized applications through the ini-
146  tialization of clusters consisting of worker machines, known
146  as *nodes*, which host these applications [\[2\], ](#_page12_x309.71_y426.72)[\[18\]. ](#_page13_x48.80_y241.34)<a name="_page2_x227.87_y146.93"></a>The cluster
146  is managed by the *Control Plane*, also referred to as the
146  *master*, which oversees both the worker nodes and the con-
146  tainers within the cluster. Each worker node, under the
146  supervision of the Control Plane, executes the containerized
146  applications [\[19\]. ](#_page13_x48.80_y260.44)<a name="_page2_x105.58_y206.88"></a>REST API is an architectural style for
146  web-based applications that enables stateless information
146  exchange between client and server using standard HTTP
146  methods. Its simplicity and scalability make it widely used
146  for cloud resource management and service integration.

163 Toprotectcontainercomponentsfromadversaries,various

164  security mechanisms are employed within cloud environ-
164  ments to mitigate data leakage risks. Initially, container
164  components that oversee cloud operations are configured by
164  administrators to prevent external exposure. Subsequently,
164  authentication among nodes is facilitated through token
164  usage,whichverifiestheauthenticityofmessagesoriginating
164  from trusted nodes within the cluster. Moreover, when
164  administrators access a component, robust access control is
164  enforcedviaRole-BasedAccessControl(RBAC),predicated
164  on precise administrative configurations.

174 Nonetheless, if these component settings are inadequately

175  configured due to administrative oversight, unauthorized
175  third parties may gain access to components exposed to the
175  Internet, thereby obtaining unfettered access to the resources
175  of the cloud cluster. In such instances, the inherent simplicity
175  and flexibility of the REST API could paradoxically become
175  detrimental, elevating the risk of significant exposure of
175  resource and system data.
175  A. MOTIVATION
175  We define Misconfigured Container Components (MCC)
175  as components with erroneous configurations that, when
175  exposed to the Internet, facilitate unauthorized access and
175  potential data exfiltration from the container system. The
175  exposed container components such as Kube-apiserver,
175  Kubelet, and Docker daemon pose significant security
175  risks, as they provide adversaries with potential attack
175  vectors. Exploiting their HTTP-based interfaces can allow
175  unauthorized access to systems and resources [\[13\], ](#_page13_x48.80_y65.45)[\[17\].](#_page13_x48.80_y204.32)
175  For instance, inadequate security configurations may enable
175  adversaries to leverage vulnerabilities in the REST API
175  components, resulting in privilege escalation, unauthorized
175  access to sensitive information, or execution of privileged
175  commands within the container environment [\[20\], ](#_page13_x48.80_y288.50)[\[21\].](#_page13_x48.80_y307.59)
175  Moreover, adversaries can use these attack paths to move
175  laterally and extract data or install ransomware within cloud

![Image Description](images/threats-in-container-systems-m-r979304/image-001.png)

**FIGURE 1.** Attack vectors in misconfigured container components (MCCs).

environments they cannot directly access [\[15\], ](#_page13_x48.80_y130.53)[\[16\], ](#_page13_x48.80_y158.59)[\[17\]. ](#_page13_x48.80_y204.32)199 Adversaries may also target MCC for Denial-of-Service 200 (DoS) attacks, potentially disrupting services and causing 201 significant damage to organizations. Thus, it is critical 202 to understand the characteristics of MCC and configure 203 container components securely to reduce exposure to the 204 Internet. 205

2. ATTACK<a name="_page2_x297.08_y342.05"></a> VECTORS OF CONTAINER COMPONENTS 206 Ourresearchtargetscontainercomponentsthatareexposedto 207 the Internet and publicly accessible due to misconfigurations 208 within the container environment. Specifically, we focus 209 on components utilizing the REST API within Docker 210 and Kubernetes environments. These components include 211 the Docker daemon, Docker registry API, kube-apiserver, 212 kubelet, and etcd. Each of these components presents unique 213 attack vectors (**A1**-**A5**) to adversaries, as shown in Figure[ 1.](#_page2_x297.08_y55.10) 214
1) A1. DOCKER DAEMON 215 Anonymous access might be enabled when initializing the 216 Docker daemon by manually. Adversaries may gain access 217 to the Docker commands as if they were operating their 218 own Docker daemon. For example, they can list images 219 and containers and even run commands on containers. This 220 componentmaycontributetoaremotecodeexecution(RCE) 221 vector. 222
1) A2. DOCKER REGISTRY API 223 The Docker Registry API provides interfaces for accessing 224 Docker images. If misused, adversaries can extract private 225 images from unauthenticated registries, allowing them to 226 analyze configurations and identify vulnerabilities in the 227 applications contained within the images. 228
1) A3. KUBE-APISERVER 229 Kube-apiserver serves as the central control plane for a 230 <a name="_page2_x249.93_y684.74"></a><a name="_page2_x274.89_y684.74"></a>Kubernetes cluster and provides a REST API for managing 231 the cluster state. It does not exist on the worker node, 232 only on the control plane. By attacking the Kube-apiserver, 233
234  adversaries can enumerate all of the running containers in a
234  <a name="_page3_x297.08_y55.10"></a>cluster.
234  4) A4. KUBELET
234  Kubelet,operatingasanodeagentoneachnodeinthecluster,
234  is primarily responsible for managing containers on their
234  respective nodes. Kubelet servers provide adversaries with
234  RCE vector. System commands can be executed inside the
234  containersthatpermitanonymousauthentication.AsKubelet
234  runs on each node, every misconfigured Kubernetes node has
234  an RCE vector.

![Image Description](images/threats-in-container-systems-m-r979304/image-002.png)

**FIGURE 2.** An example of REST API attack.![Image Description](images/threats-in-container-systems-m-r979304/image-003.png)

VOLUME 12, 2024 192935

244  5) A5. ETCD
244  etcd is a key-value store that serves as the fundamental exposed servers, adversaries first need to attain the necessary
244  backing repository for all cluster data within the Kubernetes information, including the open ports of the targeted servers. 284
244  system.Itiscommonlyusedtostoreanddistributepasswords This can be achieved by scanning or searching for open ports 285
244  and configuration settings. Adversaries may exploit exposed on the targeted servers. For example, adversaries may scan 286
244  etcd servers to access or disclose Kubernetes configurations, all open ports of the targeted servers or the whole network 287
244  secret values, and authentication data, potentially revealing address of targeted organizations using port scanning tools 288
244  server credentials. like nmap [\[23\]. ](#_page13_x48.80_y345.77)<a name="_page3_x355.52_y300.14"></a>Afterward, adversaries can visit the ports via 289290 <a name="_page3_x36.17_y320.09"></a>HTTP to gather HTTP information to determine whether the 291
244  C. THREAT MODEL services of open ports are Kubernetes or not. 292
244  When configuring a containerized system, administrators
244  may inadvertently misconfigure component settings due 

## III. MEASUREMENT METHODOLOGY

244  to oversight. Such misconfigurations, particularly involving This section describes the preliminary steps undertaken to 294
244  authentication mechanisms or access controls, can create measureMCCalongwiththemethodologyofdatacollection, 295
244  significantsecurityvulnerabilities.MCCscanserveaspoten- the approach to component identification, and the ethical 296
244  tial attack vectors for adversaries. Since these components considerations that must be taken into account. 297
244  often provide a REST API, adversaries can readily access the
244  servers and invoke the API over HTTP once a misconfigured A. DATA COLLECTION 298 server is identified. Shodan [\[24\] is](#_page13_x48.80_y364.86)<a name="_page3_x348.48_y432.67"></a> a search engine that enables its users to

261 The goal of attacking misconfigured MCCs is to distribute conduct searches for diverse categories of internet-connected 299

262 maliciousapplicationsbyexecutingcodeonKubernetespods servers. They provide an API which helps access to the 300301 263

264  (i.e., a group of containers sharing the same resources). comprehensive Shodan dataset. This API enables users to 302
264  The attack method is straightforward: adversaries can attack selectively obtain specific information aimed at their require- 303 servers by calling REST API via HTTP using<a name="_page3_x212.00_y502.46"></a> web browsers ments from the data stored within the Shodan. Utilizing
264  or command-line tools such as curl [\[22\]. ](#_page13_x48.80_y326.68)To worsen the the Shodan API, we systematically collect data regarding 304305 267

     situation, Kube-apiserver and Kubelet servers are exposed externally exposed components. Specifically, we gather

268  to the Internet by default. In other words, an adversary only informationonopenports,HTTPheaders,HTTPcontent,and 306
268  needs to identify a misconfigured and exposed server, gain various protocols. By processing this data, we do not need 307308 270
271  unauthorized access, and execute malicious code through the to access the servers directly. In our comprehensive dataset, 309
271  REST API. 1,003,947 IP addresses are compiled, and we can classify 310 them through the distinct signatures of each component type. 311
271  D. MOTIVATING EXAMPLE The data we collect reflects the state of the server on January 312
271  Figure[2](#_page3_x297.08_y55.10)showsareal-worldexampleattackscenariotargeting 03, 2023. Table[ 2 ](#_page4_x297.08_y56.59)shows the overview of our collected data. 313
271  a Kube-api-server (A3). In this scenario, the Kube-api-
271  server has no authentication and is publicly accessible<a name="_page3_x297.08_y623.38"></a> B. COMPONENT SIGNATURES 314
271  due to misconfiguration. Adversaries begin by gathering Our approach is grounded in the observation that each 315
271  information about active containers within the target system, container component exhibits distinct characteristics. For 316
271  exploiting the Kube-apiserver (1). Using the obtained data, instance, the Kube-apiserver and Kubelet components gen- 317
271  they identify a vulnerable container and proceed to exploit erate different HTTP messages. We leverage three key 318
271  the known vulnerabilities. This is achieved by executing features: i) HTTP response headers, ii) HTTP content, and 319
271  malicious commands through API requests directed at the iii) HTTP/HTTPS usage. By extracting unique signatures 320
271  compromised Kube-apiserver (2). In order to target the from these features, we can accurately identify each compo- 321

VOLUME 12, 2024 

D. Choi et al.: Uncovering Threats in Container Systems: A Study on MCC in the Wild![ref2]

![Image Description](images/threats-in-container-systems-m-r979304/image-004.png)

![ref1]

<a name="_page4_x36.17_y55.10"></a><a name="_page4_x297.08_y56.59"></a>**TABLE 2.** Distribution of MCCs. The data collected represents the status of the server as of January 3, 2023.

![Image Description](images/threats-in-container-systems-m-r979304/image-005.png)

VOLUME 12, 2024 192937

**FIGURE 3.** Examples of HTTP response headers of server signatures.

Some of x-kubernetes headers are redacted.

Table[ 1 ](#_page4_x36.17_y186.61)summarizes the protocols that are available for each 356

<a name="_page4_x36.17_y186.61"></a>component. 357 **TABLE 1.** Allowed protocols for each server.

VOLUME 12, 2024 

![Image Description](images/threats-in-container-systems-m-r979304/image-006.png)

322  nent. However, to adhere to ethical considerations outlined in
322  Section[ III-C,](#_page4_x297.08_y212.54) we avoid directly accessing these components.
322  Instead, we utilize the Shodan API, which provides both
322  HTTP header and content information for each component,
322  allowing us to identify them without direct interaction. The
322  rationale behind each feature is as follows:
322  1) HTTP RESPONSE HEADERS
322  The Kubernetes API server, Kube-apiserver, includes
322  two additional HTTP response headers: *x-kubernetes-*
322  *pf-flowschema-uid* and *x-kubernetes-pf-prioritylevel-uid*.
322  These headers provide details about the flow schema that
322  matched the request and the priority level assigned to
322  it, respectively. In the case of the Docker Registry API,
322  the HTTP response includes the *Docker-Distribution-Api-*
322  *Version* header, indicating the API version of the Docker
322  Registry API component. Figure [3](#_page4_x36.17_y55.10) illustrates how these
322  HTTP headers appear in practice.
322  2) HTTP CONTENT
322  Exposed components exhibit distinct HTTP content
322  depending on the specific component. For example, the
322  Kube-apiserverreturnsresultsinJSONformat,whichinclude
322  keys such as *kind*, *apiVersion*, and *metadata*, among others.
322  Incontrast,whenaccessingtheKubeletserverthroughHTTP,
322  it responds with the message: ‘‘*The client has sent an HTTP*
322  *request to an HTTPS server*’’. Similarly, the etcd component
322  responds with a *404 page not found* page, while the Docker
322  daemon returns a JSON format containing only a single key:
322  *message*. Lastly, when accessing the Docker Registry API,
322  it returns a blank page with an HTTP status code of 200.
322  3) HTTP/HTTPS USAGE
322  Although each component is exposed to the web, each uses
322  two different protocols unique to it: HTTP and HTTPS. For
322  instance, while the kube-apiserver permits HTTPS protocol
322  to access, it does not provide access through HTTP protocol.
3. ETHICAL<a name="_page4_x297.08_y212.54"></a> CONSIDERATION 358 In this paper, our measurement is divided into two parts: 359

   (i) measuring MCCs at Internet scale (Section[ IV)](#_page4_x297.08_y646.99) and (ii) 360 measuring vulnerable servers in real-world case (Section[ V](#_page8_x36.17_y364.19)). 361 Forthefirstpart,weaimtoidentifythenumberofexposed 362 servers on the Internet. However, conducting direct scans on 363 unauthorized servers can raise ethical concerns, as it may 364 lead to the collection of more information than is necessary. 365 To address this, we rely on the Shodan API to gather only the 366 required information, such as open ports and HTTP headers, 367 without directly interacting with the servers. Importantly, 368 we do not exfiltrate any data or compromise personal privacy 369 duringourmeasurements.Thisapproachallowsustoidentify 370 server types without direct access. In other words, we avoid 371 accessing or collecting sensitive data and do not engage in 372 any intrusive actions during our Internet-scale measurement. 373 Inthelattercase,togainadeeperunderstandingofexposed 374 Kubernetes threats, we conducted our experiments within an 375 institutionalenvironment.Toevaluatevulnerabilities,wecol- 376 laborated with the institution’s network and information 377 security teams. An official document was issued to these 378 teams to support our study and ensure its safety. We adhered 379 to their guidelines and obtained formal permission before 380 proceeding with our assessments. 381 Throughout our experiments, we ensured that no privacy 382 was breached and no sensitive data was compromised. Our 383 objectivewassolelytoconfirmthepresenceofvulnerabilities 384 without impacting any services. For example, we used 385 non-intrusive commands, such as the date command in 386 Linux, to verify that remote code execution was possible 387 without affecting server operations. At the conclusion of 388 our study, we disclosed our findings to the relevant teams 389 via email, resulting in all identified vulnerabilities being 390 patched. Consequently, no harm was done in any of the 391 cases. 392

   <a name="_page4_x297.08_y646.99"></a>

## IV. INTERNET SCALE MEASUREMENT

This section discusses our findings regarding worldwide 394 exposed Kubernetes and Docker components. Our measure- 395 ment uncovers how many they are, what they are, and who 396 they are. We also discover the attributes of the identified 397 servers. 398

VOLUME 12, 2024 
500. Choi et al.: Uncovering Threats in Container Systems: A Study on MCC in the Wild ![ref1]![ref2]

<a name="_page5_x36.17_y55.10"></a>**FIGURE 4.** The number of cloud service providers running MCCs.![Image Description](images/threats-in-container-systems-m-r979304/image-007.png)

399  <a name="_page5_x297.08_y55.10"></a>A.<a name="_page5_x36.17_y256.00"></a> EXPOSURE FROM MISCONFIGURATION
399  The empirical evidence presented in this section quantita-
399  tively demonstrates the prevalence of a significant number of
399  components exposed to the attacks discussed in Section[ II-C.](#_page3_x36.17_y320.09)
399  1) DISTRIBUTION OF MCCS
399  We identified a total of 1,003,947 MCCs, with their
399  distribution summarized in Table[ 2.](#_page4_x297.08_y56.59) Of these, approximately
399  three-quarters are Kube-apiserver instances, followed by
399  Kubelet instances. Specifically, we found 1,000,403 exposed
399  Kubernetes components, consisting of 744,612 Kube-
399  apiserver, 252,326 Kubelet, and 3,465 etcd components. For
399  Docker, we identified 2,680 exposed Docker Registry HTTP
399  APIs and 844 Docker daemons.
399  2) MCCS IN PUBLIC CLOUDS
399  To identify the cloud services that have MCCs, we utilize
399  a dataset of public IP addresses [\[25\], ](#_page13_x48.80_y383.96)<a name="_page5_x184.79_y467.16"></a>[\[26\], ](#_page13_x48.80_y403.05)<a name="_page5_x207.16_y467.16"></a>[\[27\]. ](#_page13_x48.80_y422.14)<a name="_page5_x229.53_y467.16"></a>Consistent
399  with cloud service market share, AWS occupies the highest
399  proportion about 38%, followed by Google and Azure.
399  Approximately 6.5% of the exposed servers cannot be
399  determined to a specific cloud service provider. Figure [4](#_page5_x36.17_y55.10)
399  illustrates the distribution of servers across various cloud
399  service providers. This result highlights that MCCs are
399  pervasive in public clouds, allowing adversaries to target a
399  large amount of exposed hosts.
399  3) DEFAULT PORT USAGE
399  Each container component has its own default service ports.
399  For example, Kube-apiserver and Kubelet typically operate
399  on ports 6443 and 10250, respectively. These defaults can
399  be manually altered during Kubernetes initialization, such
399  as by using the -secure-port flag when starting the
399  Kube-apiserver.However,weobservethatadministratorsrely
399  on default ports in the wild. The ‘‘Open Ports’’ column
399  in Table[ 2 ](#_page4_x297.08_y56.59)lists the actual ports identified in our findings
399  for each server component. For instance, the predominant
399  port used by Kube-apiserver is port 443, accounting for

![Image Description](images/threats-in-container-systems-m-r979304/image-008.png)

![Image Description](images/threats-in-container-systems-m-r979304/image-009.png)

**FIGURE 5.** Difference in HTTP content between a server with anonymous access allowed and one with anonymous access not allowed.

approximately 89.3% of the observed instances, followed by 434 ports 6443 (7.7%) and 10250 (2.7%), with other observed 435 ports including 8443 (0.1%), 31337 (0.05%), and 7443 436 (0.04%). Similarly, for Docker, the default port 2375 has 437 the highest proportion of usage, observed in 91.1% of 438 instances, followed by ports 4243 (3.5%) and 2376 (1.7%). 439 The remaining 3.8% of Docker instances utilize other ports, 440 such as 5000 (0.95%), 5555 (0.83%), and 80 (0.6%). 441

4) ANONYMOUS ACCESS IN KUBERNETES 442 Kubernetes handles unauthenticated requests as anonymous, 443 assigning them the username *system:anonymous*. If this user 444 is granted access to \*, it can access all resources within 445 the cluster, making it possible for an adversary to leak the 446 entire list of pods and nodes through the REST API. Thus, 447 detecting this misconfiguration can be as simple as checking 448 for the presence of the *system:anonymous* string in the HTTP 449 content, as shown in Figure[ 5.](#_page5_x297.08_y55.10) The HTTP content will differ 450 depending on whether anonymous access is permitted or not. 451 Unfortunately, in the Kubernetes Role-Based Access 452 Control (RBAC) model, anonymous access is enabled by 453 default [\[28\]. ](#_page13_x48.80_y441.23)<a name="_page5_x344.60_y660.83"></a>As a result, the number of Kubernetes servers 454 allowing anonymous access is over six times higher than 455 thosethatdonot.Approximately86%ofserversallowanony- 456 mous access, while only 14% have this feature disabled. This 457 disparity is due to the default configuration, which can be 458

VOLUME 12, 2024 192939
500. Choi et al.: Uncovering Threats in Container Systems: A Study on MCC in the Wild ![ref1]![ref2]

<a name="_page6_x36.17_y56.59"></a>**TABLE 3.** Top 10 exposed versions of Kube-apiservers, Docker daemon, and etcd.

![Image Description](images/threats-in-container-systems-m-r979304/image-010.png)

VOLUME 12, 2024 
500. Choi et al.: Uncovering Threats in Container Systems: A Study on MCC in the Wild ![ref1]![ref2]

**TABLE 4.** List of CVEs by exposed version.

![Image Description](images/threats-in-container-systems-m-r979304/image-011.png)

459  mitigated by manually setting the -anonymous-auth flag
459  <a name="_page6_x402.52_y288.40"></a><a name="_page6_x439.47_y312.49"></a>to false during Kubernetes server initialization.

<a name="_page6_x363.21_y348.52"></a>***Finding I***. We found that over 86% of MCCs operate with default![Image Description](036-threats-in-container-systems-m-r979304/Aspose.Words.09daf9b9-5e48-42df-bb98-806092923703.024.png) configurations (e.g., ports, anonymous access), and manyarehostedonmajorpubliccloudplatforms,providing adversaries with opportunities to exploit these components. Although administrators can modify these settings during deployment, secure configurations are often not applied in practice. The key to reducing the risk of attack is to ensure these components are not exposed to the Internet.

461

462  B. DISTRIBUTION OF EXPOSED VERSIONS
462  Identifying the software version of a target is cru-
462  cial for adversaries, as it enables them to pinpoint
462  exploitable vulnerabilities. An attack that leverages a known
462  vulnerability in a specific software version is referred to as a
462  ‘‘1-day attack.’’
462  1) FEASIBILITY OF 1-DAY ATTACKS
462  To evaluate the feasibility of such attacks in MCCs,
462  <a name="_page6_x402.68_y564.71"></a>we analyzed the distribution of exposed Kubernetes and
462  Docker versions. Table[ 4 ](#_page6_x36.17_y210.02)summarizes major CVEs affect-
462  ing popular container components such as Kube-apiserver,
462  Docker Daemon, and etcd. To determine if software versions
462  are a major factor, we conducted an in-depth analysis of
462  exposed versions for each MCC. Table[ 3 ](#_page6_x36.17_y56.59)lists the top 10 most
462  exposed versions for each MCC.
462  2) EXPOSED VERSIONS IN KUBE-APISERVERS
462  The *Kube-apiservers* column in Table [3](#_page6_x36.17_y56.59) presents the top
462  10mostexposedKubernetesversions.Thelatestreleaseasof
462  January 2023 is v1.25 [\[29\], ](#_page13_x48.80_y469.03)<a name="_page6_x142.11_y708.65"></a>which was released in December
462  2022. However, our dataset reveals that the most commonly

<a name="_page6_x36.17_y210.02"></a>operating versions are v1.21.14 and v1.22.15, both of which 482 were released before October 2022 and together account 483 for over 50% of all observed instances. Notably, v1.21.14, 484 the most widely used version, is vulnerable to CVE-2022- 485 3294 and CVE-2022-3172, while v1.22.15, the second most 486 prevalent version, also has known vulnerabilities, including 487 CVE-2022-3294 [\[9\], ](#_page12_x309.71_y601.71)[\[30\]. ](#_page13_x48.80_y488.12)By exploiting CVE-2022-3294, 488 adversaries can bypass security restrictions, redirecting 489 requests to private networks [\[31\]. ](#_page13_x48.80_y507.21)Similarly, CVE-2022- 490 3172 can be leveraged to perform URL redirection attacks, 491 potentially resulting in credential theft or leakage of sensitive 492 information [\[32\].](#_page13_x48.80_y526.30) 493

3) EXPOSED VERSIONS IN DOCKER DAEMON 494 The *Docker Daemon* column in Table [3](#_page6_x36.17_y56.59) shows the top 495 10 most exposed Docker daemon versions. The latest 496 version as of January 2023 is v20.10.22 [\[33\], ](#_page13_x48.80_y563.33)<a name="_page6_x486.84_y408.78"></a>released in 497 December 2022. However, our dataset indicates that the 498 most commonly used versions are v18.09.7 and v18.05.0, 499 both of which were released before October 2022 and are 500 known to have security vulnerabilities. Specifically, these 501 versions are susceptible to several CVEs. For instance, 502 by exploiting CVE-2019-5736, adversaries can achieve 503 privilege escalation by overwriting the host runc binary, 504 allowing an adversary with access to the host file system to 505 gain root privileges [\[34\]. ](#_page13_x48.80_y582.42)<a name="_page6_x392.72_y516.54"></a>Similarly, CVE-2019-16884 allows 506 adversaries to modify Docker images without detection [\[35\]. ](#_page13_x48.80_y601.51)<a name="_page6_x535.80_y528.67"></a>507 Additionally, exploiting CVE-2021-21284 enables privilege 508 escalation within Docker instances running with the *–userns-* 509 *remap* option enabled [\[36\].](#_page13_x48.80_y620.61) 510
3) EXPOSED VERSIONS IN ETCD 511 The *etcd* column in Table[ 3 ](#_page6_x36.17_y56.59)lists the top 10 most exposed 512 etcd versions. The latest release as of January 2023 is v3.5.7, 513 which was released in December 2022 [\[37\]. ](#_page13_x48.80_y639.70)<a name="_page6_x477.09_y624.96"></a>However, our 514 dataset shows that the most commonly operating versions 515 are v3.3.12 and v3.3.8, both released prior to October 516 2022. These versions are vulnerable to several CVEs, 517 such as CVE-2018-16886 [\[38\] and](#_page13_x48.80_y658.79)<a name="_page6_x422.53_y672.78"></a> CVE-2023-32082 [\[39\]. ](#_page13_x48.80_y677.88)<a name="_page6_x535.80_y672.78"></a>518 By exploiting CVE-2018-16886, adversaries can bypass 519 the authentication mechanism [\[38\], ](#_page13_x48.80_y658.79)while CVE-2023-32082 520 allows unauthorized access to key names even when read 521 permissions are not granted [\[39\].](#_page13_x48.80_y677.88) 522

<a name="_page7_x36.17_y56.59"></a>**TABLE 5.** Reverse DNS lookup results. The abbreviation **Gov.** denotes governmental organizations, **Edu.** represents educational institutions, **F500** refers to Fortune 500 companies, and **Orgs.** signifies other organizations.

![Image Description](images/threats-in-container-systems-m-r979304/image-012.png)

***Finding II***. We found that MCCs are susceptible to known vulnerabilities,![Image Description](036-threats-in-container-systems-m-r979304/Aspose.Words.09daf9b9-5e48-42df-bb98-806092923703.026.png) often referred to as ‘‘1-day attacks.’’ The primarycauseisthatadministratorsfrequentlyfailtoupdate MCC software versions, even six months after a new release. This allows adversaries to exploit known CVEs to escalate privileges and access sensitive data.

523

524  C. MCCS FROM KNOWN ORGANIZATIONS
524  We now analyze which entities are operating the MCCs. For
524  this, we aim to reveal their domain names by resolving IP
524  addresses of the identified MCCs.
524  1) OBTAINING DOMAIN NAMES
524  The acquisition of special domain names is restricted to
524  a specific group; therefore, identifying a particular domain
524  can serve as a means to determine who they are. For
524  example,the.gov domaincanonlybeusedbygovernmental
524  institutes.Forthis,weexaminethemethodologyofretrieving
524  DNS information based on an IP address. Our proposed
524  approach involves utilizing the PTR record type to query
524  the reverse DNS database of the Internet. By leveraging
524  this reverse DNS database, IP addresses can be mapped to
524  their corresponding domain names. We use getaddrinfo
524  and gethostbyaddr functions from Python socket
524  library [\[40\] to](#_page13_x309.71_y65.45) perform this process. We also use ipinfo [\[27\]](#_page13_x48.80_y422.14)
524  service to obtain DNS information for an IP address.
524  Through these methods, a total of 748,674 IP addresses are
524  successfully converted out of the collected IP. We categorize
524  the domains that are operating MCCs into three groups: (i)
524  governments, (ii) educational institutions, (iii) enterprises,
524  and(iv)organizations.TheresultsaresummarizedinTable[5.](#_page7_x36.17_y56.59)
524  2) MCCS IN GOVERNMENTS
524  Government web pages often use domains ending in
524  .gov or gov.xx. Our investigation uncovered a total of
524  21 government-related MCCs exposed on the Internet across
524  15 institutions. These components span various government
524  servers, including municipal websites, ministry portals,
524  regional government sites, and climatology websites. Since
524  these servers are frequently part of confidential networks,
524  administrators must exercise special care when managing
524  MCCs to mitigate potential security risks.
3) MCCS IN EDUCATIONAL INSTITUTIONS 557 In the case of educational institutions, such as universities or 558 schools, commonly use domain names that end with either 559 .edu or .ac.xx. As research institutes or research groups 560 are often affiliated with universities, they frequently have 561 this type of domain names. In a total of 38 educational 562 institutes, 284 MCCs have been identified, each of which 563 is exposed to the Internet. These institutions encompass a 564 broad range of academic institutions, including Ivy League 565 universities, national universities, Institute of Technology, 566 and supercomputer research institutes. 567
3) MCCS IN ENTERPRISES 568 Enterprises are also vulnerable to the risks associated 569 with misconfigured servers. A notable example is Tesla’s 570 incident [\[41\], ](#_page13_x309.71_y84.44)<a name="_page7_x348.98_y245.46"></a>where hackers exploited their AWS instances 571 for cryptojacking. To identify companies running MCCs, 572 we compiled a list of Fortune 500 companies and their 573 domain names [\[42\]. ](#_page13_x309.71_y112.40)<a name="_page7_x376.23_y281.50"></a>The Fortune 500 is an annual ranking 574 published by Fortune magazine, listing the top 500 largest 575 U.S. corporations based on total revenue for their respective 576 financial years [\[43\]. ](#_page13_x309.71_y149.06)<a name="_page7_x377.24_y317.54"></a>Our analysis revealed that four enter- 577 prisesareoperatingatotalof36misconfiguredservers.These 578 companies are large corporations listed on the NYSE and 579 NASDAQstockexchanges,eachwithamarketcapitalization 580 in the multi-billion dollar range. Additionally, we found one 581 company exposing both development and storage containers 582 to the Internet. 583
3) MCCS IN ORGANIZATIONS 584 The use of the .org domain encompasses a wide range of 585 organizations, including sole proprietors, small businesses, 586 large corporations, and nonprofit organizations, and even 587 for personal purposes such as running a personal blog. 588 Our investigation has revealed that organizations using this 589 domain operate a total of 1,333 MCCs. 590

<a name="_page7_x82.20_y504.66"></a>***Finding III***. Even widely recognized web domains, including![Image Description](036-threats-in-container-systems-m-r979304/Aspose.Words.09daf9b9-5e48-42df-bb98-806092923703.027.png) 21 government-related entities, 284 educational institutions, and 36 leading enterprises, are operating MCCs. As these containers likely store sensitive user information, such as authentication data, attacks on these MCCs could result in significant real-world consequences.

591

### 4. BLOCKLISTED 

MCCS 592 An IP blocklist is a list of IP addresses that have been 593 flagged as sources of spam, malware, or other malicious 594 activities. These lists are used to facilitate collaboration and 595 knowledge-sharing among security experts. For example, 596 Computer Emergency Response Teams (CERTs) use IP 597 blocklists to enhance their incident response capabilities 598 and strengthen their cybersecurity posture. In this context, 599 we aim to leverage this knowledge to determine whether the 600 identified MCCs are associated with any IP blocklists. 601
602  1) ANALYZING BLOCKLISTED IP ADDRESSES
602  We collected a total of 3,380,903 IP addresses associated
602  with malicious activities from publicly available IP block-
602  lists [\[44\], ](#_page13_x309.71_y168.06)<a name="_page8_x73.37_y100.10"></a>[\[45\]. ](#_page13_x309.71_y187.05)<a name="_page8_x97.00_y100.10"></a>We then examined whether any MCC IP
602  addresses matched those on these blocklists. Our analysis
602  revealed that 1,071 MCC IP addresses were listed on the
602  blocklists, indicating potential links to servers that may
602  have been compromised and exploited in cyberattacks,
602  such as serving as command-and-control (C2) botnets or
602  being utilized by cyber threat actors. Notably, Kubelet
602  was the most frequently listed component, appearing in
602  707 instances (69.4%), followed by Kube-apiserver (24.9%),
602  Docker Registry API (2.5%), and Docker (2.4%). Given that
602  Kubelets offer vectors for remote code execution (RCE),
602  their frequent appearance on the blocklist suggests they may
602  havebeenleveragedasentrypointstocompromiseadditional
602  servers.

***Finding IV***. The blocklists include a total of over 1,000![Image Description](036-threats-in-container-systems-m-r979304/Aspose.Words.09daf9b9-5e48-42df-bb98-806092923703.028.png) MCCs. These components are of significant concern astheymayhavealreadybeencompromisedorexploitedin cyberattacks. This observation is supported by the fact that there are a higher number of Kubelet components serving as RCE vectors compared to Kube-apiserver.

## V. REAL-WORLD CASE STUDY

620  Although MCCs are acknowledged as susceptible to attacks,
620  the presence of actual vulnerabilities within MCCs warrants
620  further investigation. Therefore, we engaged with organi-
620  zations operating container environments and conducted
620  empirical research to assess the real-world vulnerability of
620  MCCs and acquire a comprehensive understanding of the
620  identified MCC threats. In order to evaluate the potential
620  vulnerabilities, we established a working relationship with
620  the institution’s campus network and information security
620  teams.

631 The aforementioned institute is a prestigious national

632  research and higher education institution with an extensive
632  infrastructure including hundreds of laboratories. It serves
632  as a hub for a significant workforce of over ten thousand
632  members, including employees, students, and professors.
632  To ensure the maintenance of a robust security posture, the
632  institute is subject to periodic security audits. These audits
632  play a vital role in evaluating and enhancing the security
632  measures implemented within the operations.
632  A. ETHICAL CONSIDERATIONS
632  To guarantee the safety of our research, our works were sup-
632  ported by an official document issued to the aforementioned
632  teams. We followed their guidelines and obtained permission
632  from them. Throughout the duration of our experiments,
632  we ensured that neither privacy was breached nor any
632  sensitive data was compromised, non-invasive manner had
632  beendone.Asourprimaryobjectivewasonlytoascertainthe

existence of vulnerabilities, we did not conduct any impact 648 on the servers. For instance, by using commands unrelated to 649 serversensitivity,suchastheLinuxdate command,wewere 650 able to confirm the possibility of remote code execution. 651

2. SCANNING METHODOLOGY 652 The institute’s network comprises four branches with a 653 total of 157,082 IP addresses, encompassing dormitories, 654 servers, and personal computers. Our scanning methodology 655 is divided into three high-level stages: (i) identifying open 656 ports for each IP address, (ii) determining the type of 657 server, and (iii) verifying vulnerabilities and potential attack 658 scenarios. 659
1) STAGE I: PORT SCANNING 660 To assess the online status and accessibility of endpoints 661 on the Internet, we utilize zmap [\[46\], a](#_page13_x309.71_y206.04)<a name="_page8_x448.61_y258.04"></a> high-speed, single- 662 packet scanning tool that can efficiently cover large IP 663 addressranges.Ourscanningmethodologytargetsthedefault 664 ports of each component, as well as additional port numbers 665 identified in Section [IV-A.](#_page5_x36.17_y256.00) To reduce the risk of false 666 negatives, we perform multiple scans across various time 667 zones, including both morning and evening hours, and on 668 different days of the week. 669
1) STAGE II: SERVER IDENTIFICATION 670 Not all servers with open ports correspond to container 671 components, so we must ensure that our scanning results are 672 within the defined scope. To achieve this, we use the server 673 signatures described in Section[ III-B ](#_page3_x297.08_y623.38)to accurately identify 674 and classify each component. For instance, port 443 may be 675 used for hosting an HTTPS web server, and port 5000 could 676 serve as a network-attached storage (NAS) server rather than 677 a Docker Registry API server. This method helps eliminate 678 false positives from our results. 679
1) STAGE III: VULNERABILITY ASSESSMENT 680 After identifying and classifying the servers, we assess 681 their vulnerabilities by making HTTP REST requests to 682 determine if the attack scenarios outlined in Section[ II-B ](#_page2_x297.08_y342.05)are 683 feasible. For example, we send specific payloads to exposed 684 Kubelet instances to disclose a list of pods (i.e., sets of 685 containers) or execute remote commands. Each component 686 is tested with tailored payloads to accurately verify potential 687 vulnerabilities. 688
3. DISCOVERED VULNERABILITIES 689 We found that 57 MCCs within the institute are exposed, and 690 three of them are vulnerable. Three vulnerable components 691 are the Kubelet, Docker daemon and Docker Registry API 692 server. Table [6](#_page9_x36.17_y56.59) summarizes the MCCs and vulnerabilities 693 discovered from the institute. Overall, we revealed five 694 critical vulnerabilities (**V1**-**V5**): 695

VOLUME 12, 2024 192941
500. Choi et al.: Uncovering Threats in Container Systems: A Study on MCC in the Wild ![ref1]![ref2]

<a name="_page9_x36.17_y56.59"></a>**TABLE 6.** Summary of MCCs and vulnerabilities identified in the institute through our analysis.

![Image Description](images/threats-in-container-systems-m-r979304/image-013.png)

<a name="_page9_x36.17_y179.84"></a>**FIGURE 6.** The information leakage vulnerability (V2) in the Kubelet MCC.<a name="_page9_x297.08_y179.84"></a> ![Image Description](images/threats-in-container-systems-m-r979304/image-014.jpeg)![Image Description](images/threats-in-container-systems-m-r979304/image-015.jpeg)![Image Description](images/threats-in-container-systems-m-r979304/image-016.png)![Image Description](images/threats-in-container-systems-m-r979304/image-017.jpeg)Note that the privileged mode is turned on as highlighted by the red box. ![Image Description](images/threats-in-container-systems-m-r979304/image-018.png)

Some sensitive information has been redacted. 

**FIGURE 7.** Vulnerabilities in the Docker daemon MCC, with some

sensitive information redacted.

### 696  1) V1. INFORMATION LEAKAGE IN KUBE-APISERVER
696  We identified seven exposed Kube-apiserver components

### 2) V2. INFORMATION LEAKAGE IN KUBELET 704
696  none of which were found to be directly vulnerable. Among 42 Kubelet servers, we identified one vulnerable 705
696  However, four of these instances permit anonymous access server that allows sensitive information to be leaked, includ- 706
696  (Section [IV-A](#_page5_x36.17_y256.00)), enabling us to extract their versions: ing container names, image versions, environment variables, 707
696  v1.17.17, v1.25.3, and v1.24.8 (with v1.24.8 appearing podinternalIPaddresses,andcurrentlyrunningapplications. 708
696  twice). Adversaries may utilize this knowledge to exploit Figure[ 6 ](#_page9_x36.17_y179.84)shows the outcome of exploiting this vulnerability. 709
696  vulnerabilities that are associated specific software versions. Several critical attributes were exposed by sending a request

![Image Description](images/threats-in-container-systems-m-r979304/image-019.jpeg)

**FIGURE 8.** The information leakage vulnerability (V5) in the Docker Registry API MCC. Some sensitive information has been redacted.

711  to /pods on the Kubelet server. Additionally, one of the
711  identified containers was found to be running in *privileged*
711  *mode*, which poses a severe security risk. Adversaries could
711  potentially exploit this container to execute commands with
711  rootprivileges,compromisingthesecurityandintegrityofthe
711  entire system.
### 711  3) V3. INFORMATION LEAKAGE IN DOCKER DAEMON
711  We identified one vulnerable Docker daemon that allowed
711  both container list disclosure and remote code execution
711  due to misconfigured authentication. Figure [7a](#_page9_x297.08_y179.84) illustrates
711  the results of exploiting this Docker daemon via the HTTP
711  RESTAPI.Wewereabletoaccesssensitiveinformationsuch
711  as image IDs, image names, container names, and internal
711  IP addresses. Consequently, adversaries could leverage
711  image-specific vulnerabilities to carry out further attacks.
### 711  4) V4. REMOTE CODE EXECUTION IN DOCKER DAEMON
711  Figure [7b](#_page9_x297.08_y179.84) shows the attack on the same server using the docker command to extract the various information of the

728729 container. The exposed container image is busybox,[1 ](#_page10_x48.03_y721.60)and

730  the container ID begins with bfd5. We verified that remote
730  code execution over the MCC is feasible and the container
730  is running in privileged mode, allowing for the execution of
730  commands with root permissions.
### 730  5) V5. INFORMATION LEAKAGE IN DOCKER REGISTRY API
730  We found one vulnerable, exposed server regarding the
730  Docker Registry API server. The registry instance contains
730  multiple repositories. Figure [8](#_page10_x36.17_y55.10) shows their list can be
730  accessed through the /v2/\_catalog. Adversaries may
730  exploit the DELETE method to delete an existing repository
730  and then use the PUT method to upload a new repository and
730  image with the same name, thus promoting the deployment
730  of malicious images.
### 730  6) RESPONSIBLE DISCLOSURE
730  Upon completing our investigation, we emailed our findings
730  to the institute’s security team. Consequently, all discovered
730  vulnerabilities have been remediated. Notably, in every
730  instance, no harm has been incurred.

1https://hub.docker.com/\_/busybox

VOLUME 12, 2024

<a name="_page10_x36.17_y55.10"></a>***Finding V***. Although not all MCCs are vulnerable, we have demonstrated that some exhibit critical security flaws, allowing adversaries to gain access to sensitive information

and execute arbitrary code by targeting these components. Thus, ![Image Description](036-threats-in-container-systems-m-r979304/Aspose.Words.09daf9b9-5e48-42df-bb98-806092923703.036.png)ifadversariescan identifytheseserversfromexternal sources, they may exploit these MCCs to infiltrate target networks. 748

## VI. MITIGATION

749 We now present potential countermeasures for mitigating 750 these threats. 751

### A. LIMITING NETWORK EXPOSURES

752 Administrators should ensure that no MCCs are exposed 753 to the Internet to protect Kubernetes components, such as 754 Kube-apiserver, Kubelet, or etcd, from unauthorized access. 755 Tofurtherreducetheriskofunauthorizedaccessandsecurity 756 breaches, administrators should establish network security 757 measures, such as implementing firewall rules that permit 758 access only from trusted networks. Additionally, deploying 759 containercomponentsinanair-gappedenvironmentorwithin 760 a DMZ can prevent adversaries from infiltrating internal 761 networks, even if MCCs are compromised. 762

### B. AUTHENTICATION ENFORCEMENT

 763 Implementingrobustidentitymanagementpracticesisessen- 764 tial to strengthen access control and minimize the risk of 765 unauthorized access. Role in RBAC should be enforced to 766 the principle of least privilege. Every role is granted only 767 the permissions that are necessary for its function. Also, 768 nocomponentsshouldnotacceptorrespondtoanonymousor 769 unauthenticated requests. All requests must be authenticated 770 to prevent unauthorized access to sensitive information or 771 critical functions. 772

### C. FREQUENT SOFTWARE UPDATES

Regular updates help address potential security issues and 774 minimizetheattacksurface.KubernetesandDockerfacilitate 775 update mechanisms, including rolling updates [\[47\]; ho](#_page13_x309.71_y234.00)<a name="_page10_x497.58_y539.96"></a>wever, 776 they lack explicit guidelines regarding update frequencies. 777 Administrators should manually ensure that applications and 778 container platforms are maintained to the latest version by 779 updating frequently by their own strategies. Therefore, the 780 provision of official, well-defined security update strategies 781 would significantly alleviate the operational burden on 782 administrators while enhancing the overall security posture 783 of container systems. 784

### D. GUIDING SECURITY RECOMMENDATIONS

785 Kubernetes’ official documentation provides best practices 786 for secure configuration [\[2\]. ](#_page12_x309.71_y426.72)Adhering to these recom- 787 mendations can help organizations strengthen the overall 788 security posture of Kubernetes, Docker, and other container 789 <a name="_page10_x48.03_y721.60"></a>orchestration technologies. Additionally, container platforms 790

192941


500. Choi et al.: Uncovering Threats in Container Systems: A Study on MCC in the Wild ![ref1]![ref2]
791  should display appropriate warnings—similar to context
791  integrity warnings in the privacy domain—when sensitive
791  configurations are enabled during deployments.

### E. CLOUD MOVING TARGET DEFENSES

791  The static nature of MCCs—such as fixed IP addresses and
791  ports—makesiteasierforadversariestoidentifyandinfiltrate
791  internal networks. Implementing moving target defenses
791  that randomize these attributes can mitigate such threats.
791  For instance, port randomization [\[48\] ef](#_page13_x309.71_y252.99)<a name="_page11_x195.86_y173.36"></a>fectively thwarts
791  attempts to detect open ports in MCCs, while IP address
791  randomization[\[49\]and](#_page13_x309.71_y280.95)<a name="_page11_x112.06_y197.44"></a>topologyobfuscation[\[50\]](#_page13_x309.71_y308.91)<a name="_page11_x231.92_y197.44"></a>complicate
791  adversaries’ efforts to gather information about the network,
791  disrupting the reconnaissance needed for lateral movement
791  attacks.

## VII. DISCUSSION AND LIMITATIONS

791  This section discusses various aspects of our findings and its
791  limitations that could be enhanced in future work.

### A. BIAS IN KUBERNETES MCCS

791  Our investigation reveals that the number of Kubernetes
791  MCCs is significantly higher than that of Docker instances.
791  This disparity primarily arises due to differences in their
791  default configurations. Kubernetes components automati-
791  cally expose their web endpoints, whereas Docker requires
791  manual configuration to expose and enable the REST
791  API function during Docker daemon initialization. This
791  fundamental difference in setup contributed to the observed
791  imbalance in the number of instances between the two
791  platforms.

### B. IMPLICATIONS IN ORGANIZATION DOMAINS

791  Additionally, we address misconceptions surrounding .org
791  domains. While these domains are typically associated
791  with open-source organizations, non-profits, and other insti-
791  tutions, they are also used by individuals for personal
791  websitesorblogs.Therefore,notall.org domainsrepresent
791  official organizations, and caution should be exercised when
791  interpreting the implications of these domains within the
791  scope of our research.

### C. VULNERABILITIES OF UNEXPOSED COMPONENTS

791  It is important to recognize that *unexposed components*,
791  which are not directly accessible from the Internet, can
791  still harbor critical vulnerabilities. For instance, adversaries
791  can exploit Kubernetes’ container runtime interface (CRI-
791  O) vulnerabilities to escape containers and execute arbi-
791  trary code as root (e.g., CVE-2022-0811 [\[20\], ](#_page13_x48.80_y288.50)CVE-2022-
791  1708 [\[21\]). ](#_page13_x48.80_y307.59)These vulnerabilities arise not from exposed web
791  endpoints but from inherent flaws within the component
791  itself.Identifyingthesepotentialthreatsisessentialtoprevent
791  adversaries from stealthily exploiting them for malicious
791  purposes.

### D. TRUSTWORTHINESS OF IP BLOCKLISTS

840 Our study relied on IP blocklists to identify potentially 841 maliciousIPaddresses.However,wecannotascertainthatnot 842 all blocklisted IP addresses can be considered compromised. 843 Most of these addresses might be malicious, as expected, but 844 some could be benign IP addresses that were involved in an 845 attack in the past and have since changed their status. This 846 highlights the limitations of relying on blocklists for security 847 assessments, as they may lead to false positives. 848

## VIII. RELATED WORK

This section reviews existing studies related to our work, 850 whichcanbecategorizedintotwoareas:(i)containersecurity 851 and (ii) vulnerabilities resulting from misconfigurations. 852 Table[ 7 ](#_page12_x36.17_y56.59)provides a comparison between these studies and 853 ours. *Note that our study is the first to conduct an* 854 *Internet-wide measurement to discover MCCs in the wild* 855 *andidentifycriticalvulnerabilitiesthroughareal-worldcase* 856 *study.* 857

### A. CONTAINER SECURITY

As containers have become a crucial component of cloud 859 systems, there is a wealth of literature that highlights their 860 vulnerabilities and security threats [\[51\], ](#_page13_x309.71_y345.57)[\[52\], ](#_page13_x309.71_y373.53)[\[54\]. ](#_page13_x309.71_y438.42)For 861 example,DuarteandAntunes[\[51\]](#_page13_x309.71_y345.57)systematicallycategorized 862 the vulnerabilities of Docker-based on their causes and 863 consequencesanddemonstratedtheimportanceofstaticcode 864 analysisintheDockercodebase.Incontrast,Brady et al. [\[52\] ](#_page13_x309.71_y373.53)865 explored a continuous integration and deployment system 866 that tests the security of Docker containers, particularly 867 in cloud computing scenarios, using dynamic analysis to 868 complement the limitations of static analysis security assess- 869 ment. From a broader perspective, Sultan et al. [\[54\] ](#_page13_x309.71_y438.42)studied 870 vulnerabilities across the Docker ecosystem and not only 871 considered security threats and vulnerabilities of containers 872 but also presented real-world scenarios illustrating how 873 Docker can be compromised. Aside from the literature on 874 container vulnerabilities, other researchers have investigated 875 network-side attacks on container systems [\[55\], ](#_page13_x309.71_y466.11)[\[56\], ](#_page13_x309.71_y494.07)[\[57\], ](#_page13_x309.71_y531.00)876 [\[60\], ](#_page13_x309.71_y641.77)<a name="_page11_x313.68_y541.27"></a>[\[61\]. Li](#_page13_x309.71_y669.73)<a name="_page11_x335.01_y541.27"></a> et al. [\[55\] ](#_page13_x309.71_y466.11)conducted a survey of both academic 877 and industrial literature to systemize security challenges 878 related to serverless computing security, identifying a 879 gap between academic and industrial explanations. As a 880 defense method, Nam et al. [\[56\] ](#_page13_x309.71_y494.07)analyzed the network side 881 of container security and proposed a security-enforcing 882 networkstack,BASTION,whichcanmitigateattacksagainst 883 container networks and improve container performance 884 simultaneously. HardWhale [\[57\] ](#_page13_x309.71_y531.00)further enhances the secu- 885 rity of container networking by employing a programmable 886 hardware NIC. It offloads the entire container network 887 security stack to the hardware NIC and creates an isolation 888 layer between the NIC and the host operating system. This 889 ensures the effectiveness of the offloaded network security 890 stack even under host-compromised scenarios. 891

<a name="_page12_x36.17_y56.59"></a>**TABLE 7.** Comparison of previous studies and our work (CNI: Container Network Interface, MCC: Misconfigured Container Component, denotes fulfillment,![Image Description](036-threats-in-container-systems-m-r979304/Aspose.Words.09daf9b9-5e48-42df-bb98-806092923703.037.png) and ![Image Description](036-threats-in-container-systems-m-r979304/Aspose.Words.09daf9b9-5e48-42df-bb98-806092923703.038.png)denotes non-compliance).

![Image Description](images/threats-in-container-systems-m-r979304/image-020.png)

VOLUME 12, 2024 192947
1.   Choi et al.: Uncovering Threats in Container Systems: A Study on MCC in the Wild ![ref1]![ref2]

### B. VULNERABILITIES FROM MISCONFIGURATION

892  In addition to container security, our study is based on
892  the measurement of misconfigured or exposed systems
892  in the wild. Cui and Stolfo [\[58\] ](#_page13_x309.71_y567.92)conducted a pioneering
892  study that quantitatively measured the number of vulnerable
892  embedded devices on the worldwide web. Their work
892  drew attention to the practice of setting embedded devices
892  with default authentication by identifying over 500,000
892  exposed embedded devices across 144 countries. More
892  recently, Karl et al. [\[59\] in](#_page13_x309.71_y604.85)vestigated misconfigured authen-
892  tication of web endpoints such as Gitlab, WordPress, and
892  Jupyter. Although Kubernetes was among the 25 objects
892  considered in their work, they lacked a study focused on
892  Kubernetes, including an analysis of exposed organizations
892  and corporations missing authentication. Rahman et al. [\[10\]](#_page12_x309.71_y620.30)
892  specifically focused on Kubernetes systems and identified
892  Kubernetes components that could be affected by secu-
892  rity misconfigurations. Their work also systematized the
892  misconfigurations in Kubernetes manifests. Thanks to this
892  systematization, we can address the problem of identi-
892  fying misconfigured Kubernetes administrators and their
892  locations.

## IX. CONCLUSION

892  In this paper, we conducted a thorough investigation into
892  the security risks of misconfigured container components
892  (MCCs) in Docker and Kubernetes, focusing on their preva-
892  lenceandvulnerabilities.UsingtheShodanAPI,wecollected
892  a dataset of over a million publicly accessible IP addresses to
892  measureMCCexposure.Ourfindingsrevealedthatnumerous
892  MCCs used default settings and outdated software, making
892  them prone to 1-day attacks. We also found these MCCs
892  frequently on institutional servers and some of MCCs were
892  already blocklisted which indicates existing compromises.
892  A real-world case study further demonstrated the presence of vulnerabilities in the MCCs, identifying five critical 926 vulnerabilities within the campus network. 927

## ACKNOWLEDGMENT

*(Dongmin Choi and Hyunmin Seo contributed equally to this* 929 *work.)* 930

## REFERENCES

1. docker.<a name="_page12_x309.71_y408.13"></a> (2024). *Docker.com*. Accessed: Sep. 29, 2024. [Online]. Available: 932 https://www.docker.com/ 933
1. kubernetes.<a name="_page12_x309.71_y426.72"></a> (2024). *Kubernetes.io*. Accessed: Sep. 29, 2024. [Online]. 934 Available: https://kubernetes.io/ 935
1. [M.](#_page0_x88.66_y681.34)<a name="_page12_x309.71_y445.31"></a> A. Rodriguez and R. Buyya, ‘‘Container-based cluster orchestration 936 systems: A taxonomy and future directions,’’ *Softw., Pract. Exper.*, vol. 49, 937 no. 5, pp. 698–719, May 2019. 938
1. [C.](#_page0_x106.55_y681.34)<a name="_page12_x309.71_y472.88"></a> Pahl, ‘‘Containerization and the PaaS cloud,’’ *IEEE Cloud Comput.*, 939 vol. 2, no. 3, pp. 24–31, May 2015. 940
1. [R.](#_page1_x90.67_y75.20)<a name="_page12_x309.71_y491.47"></a> Kumar and M. C. Trivedi, ‘‘Networking analysis and performance 941 comparison of kubernetes CNI plugins,’’ in *Advances in Computer,* 942 *Communication and Computational Sciences: Proceedings of IC4S 2019*. 943 Springer, 2021, pp. 99–109. 944
1. [A.](#_page1_x106.71_y75.20)<a name="_page12_x309.71_y528.00"></a> Malviya and R. K. Dwivedi, ‘‘A comparative analysis of container 945 orchestration tools in cloud computing,’’ in *Proc. 9th Int. Conf. Comput.* 946 *Sustain. Global Develop. (INDIACom)*, Mar. 2022, pp. 698–703. 947
1. [V](#_page1_x122.74_y75.20).<a name="_page12_x309.71_y555.56"></a> Atlidakis, P. Godefroid, and M. Polishchuk, ‘‘Checking security 948 properties of cloud service REST Apis,’’ in *Proc. IEEE 13th Int. Conf.* 949 *Softw. Test., Validation Verification (ICST)*, Oct. 2020, pp. 387–397. 950
1. [A.](#_page1_x83.34_y111.23)<a name="_page12_x309.71_y583.12"></a> Martin, S. Raponi, T. Combe, and R. Di Pietro, ‘‘Docker ecosystem– 951 vulnerabilityanalysis,’’*Comput.Commun.*,vol.122,pp. 30–43,Jun.2018. 952
1. [n](#_page1_x102.58_y111.23)vd.nist.gov.<a name="_page12_x309.71_y601.71"></a> (2022). *CVE-2022-3172*. Accessed: Sep. 29, 2024. [Online]. 953 Available: https://nvd.nist.gov/vuln/detail/CVE-2022-3172 954
1. A.<a name="_page12_x309.71_y620.30"></a> Rahman, S. I. Shamim, D. B. Bose, and R. Pandita, ‘‘Security 955 misconfigurations in open source kubernetes manifests: An empirical 956 study,’’ *ACM Trans. Softw. Eng. Methodol.*, vol. 32, no. 4, pp. 1–36, 957 Oct. 2023. 958
1. Amazon<a name="_page12_x309.71_y656.57"></a> EKS. *Control Network Access To Cluster API Server End-* 959 *point*. Accessed: Sep. 29, 2024. [Online]. Available: https://docs.aws. 960 amazon.com/eks/latest/userguide/cluster-endpoint.html 961
1. M.<a name="_page12_x309.71_y684.13"></a> Katchinskiy and A. Morag. (2023). *Kubernetes Exposed: One Yaml* 962 *Away From Disaster*. Accessed: Sep. 29, 2024. [Online]. Available: 963 https://www.aquasec.com/blog/kubernetes-exposed-one-yaml-away- 964 from-disaster/ 965

966 [\[13\] ](#_page1_x84.59_y374.94)<a name="_page13_x48.80_y65.45"></a>Infosecurity Mag. (2022). *Nearly One Million Exposed Misconfigured<a name="_page13_x309.71_y65.45"></a>*967 *Kubernetes Instances Could Cause Breaches*. Accessed: 968 Sep. 29, 2024. [Online]. Available: https://www.infosecurity-magazine. 969 com/news/misconfigured-kubernetes-exposed/

970 [\[14\] ](#_page1_x217.49_y482.71)Infosecurity Mag. (2018). *The Tesla Hack is a Serious Cryptojacking* 971 *Warning*. Accessed: Sep. 29, 2024. [Online]. Available: https://www.<a name="_page13_x309.71_y112.40"></a>972 infosecurity-magazine.com/opinions/tesla-hack-cryptojacking-warning/

973 [\[15\] ](#_page1_x85.34_y518.74)Arcserve. (2023). *7 Most Infamous Cloud Security Breaches*. Accessed: 974 Sep. 29, 2024. [Online]. Available: https://www.arcserve.com/blog/7- 975 most-infamous-cloud-security-breaches

976 [\[16\] ](#_page1_x109.32_y518.74)<a name="_page13_x48.80_y158.59"></a>Y. Avrahami and S. B. Hai. (2022). *Kubernetes Privilege Escalation:* 977 *Container Escape == Cluster Admin?*. Accessed: [Online].<a name="_page13_x309.71_y168.06"></a>978 Available: https://www.blackhat.com/us-22/briefings/schedule/index. 979 html#kubernetes-privilege-escalation-container-escape–cluster-admin- 980 26344

981 [\[17\] ](#_page1_x133.30_y518.74)<a name="_page13_x48.80_y204.32"></a>Spiceworks. (2023). *How Vulnerabilities in Kubernetes Are Potential<a name="_page13_x309.71_y206.04"></a>*982 *AttackVectors*.Accessed:Sep.29,2024.[Online].Available:https://www. 983 spiceworks.com/it-security/vulnerability-

984 management/articles/kubernetes-vulnerabilities-as-attack-vectors/

985 [\[18\] ](#_page2_x227.87_y146.93)Kubernetes. (2024). *Nodes*. Accessed: Sep. 29, 2024. [Online]. Available: 986 https://kubernetes.io/docs/concepts/architecture/nodes/

<a name="_page13_x309.71_y252.99"></a>987 [\[19\] ](#_page2_x105.58_y206.88)Kubernetes. (2024). *Kubernetes Components*. Accessed: 988 Sep. 29, 2024. [Online]. Available: https://kubernetes.io/docs/concepts/ 989 overview/components/

<a name="_page13_x309.71_y280.95"></a>990 [\[20\] ](#_page2_x249.93_y684.74)nvd.nist.gov. (2022). *CVE-2022-0811*. Accessed: Sep. 29, 2024. [Online]. 991 Available: https://nvd.nist.gov/vuln/detail/cve-2022-0811

992 [\[21\] ](#_page2_x274.89_y684.74)<a name="_page13_x48.80_y307.59"></a>nvd.nist.gov. (2023). *CVE-2022-1708*. Accessed: Sep. 29, 2024. [Online].<a name="_page13_x309.71_y308.91"></a>993 Available: https://nvd.nist.gov/vuln/detail/cve-2022-1708

994 [\[22\] ](#_page3_x212.00_y502.46)man7. (2023). *Curl*. Accessed: May 22, 2023. [Online]. Available: 995 https://man7.org/linux/man-pages/man1/curl.1.html

996 [\[23\] ](#_page3_x355.52_y300.14)<a name="_page13_x48.80_y345.77"></a>nmap. (2024). *Nmap.org*. Accessed: Sep. 29, 2024. [Online]. Available:<a name="_page13_x309.71_y345.57"></a>997 https://nmap.org/

998 [\[24\] ](#_page3_x348.48_y432.67)<a name="_page13_x48.80_y364.86"></a>shodan. (2023). *Shodan.io*. Accessed: May 22, 2023. [Online]. Available: 999 https://developer.shodan.io/

<a name="_page13_x309.71_y373.53"></a>1000 [\[25\] ](#_page5_x184.79_y467.16)github. (2024). *Github.com*. Accessed: May 18, 2023. [Online]. Available: 1001 https://github.com/nccgroup/cloud\_ip\_ranges/

1002 [\[26\] ](#_page5_x207.16_y467.16)github. (2023). *Cloud IP Ranges*. Accessed: Sep. 29, 2024. [Online]. 1003 Available: https://github.com/femueller/cloud-ip-ranges/

1004 [\[27\] ](#_page5_x229.53_y467.16)<a name="_page13_x48.80_y422.14"></a>(2024).*IPinfo.io:TrustedIPDataProvider,FromIPv6ToIPv4*.Accessed: 1005 Sep. 29, 2024. [Online]. Available: https://ipinfo.io/

<a name="_page13_x309.71_y438.42"></a>1006 [\[28\] ](#_page5_x344.60_y660.83)kubernetes.io. (2024). *Authenticating*. Accessed: Sep. 29, 2024. 1007 [Online]. Available: https://kubernetes.io/docs/reference/access-authn- 1008 authz/authentication/

1009 [\[29\] ](#_page6_x142.11_y708.65)<a name="_page13_x48.80_y469.03"></a>kubernetes.io. (2023). *Docs.kubernetes.io*. Accessed: Sep. 29, 2024. 1010 [Online]. Available: https://v1-25.docs.kubernetes.io/

1011 [\[30\] ](#_page6_x402.52_y288.40)<a name="_page13_x48.80_y488.12"></a>nvd.nist.gov. (2024). *CVE-2022-3294*. Accessed: Sep. 29, 2024. [Online].<a name="_page13_x309.71_y494.07"></a>1012 Available: https://nvd.nist.gov/vuln/detail/CVE-2022-3294

1013 [\[31\] ](#_page6_x439.47_y312.49)github.co. (2023). *CVE-2022-329*. Accessed: Sep. 29, 2024. [Online]. 1014 Available: https://github.com/kubernetes/kubernetes/issues/113757

1015 [\[32\] ](#_page6_x363.21_y348.52)<a name="_page13_x48.80_y526.30"></a>paloaltonetworks.com. (2022). *New Vulnerability in Kubernetes<a name="_page13_x309.71_y531.00"></a>*1016 *CVE-2022-3172*. Accessed: Sep. 29, 2024. [Online]. Available: 1017 https://www.paloaltonetworks.com/blog/prisma-cloud/

1018 new\_vulnerability\_in\_kubernetes\_cve-2022-3172/

1019 [\[33\] ](#_page6_x486.84_y408.78)<a name="_page13_x48.80_y563.33"></a>docker.com. (2023). *Docs.docker.com*. Accessed: Sep. 29, 2024. [Online]. 1020 Available: https://docs.docker.com/engine/release-notes/20.10/#201022

1021 [\[34\] ](#_page6_x392.72_y516.54)nvd.nist.gov. (2019). *CVE-2019-5736*. Accessed: Sep. 29, 2024. [Online]. 1022 Available: https://nvd.nist.gov/vuln/detail/CVE-2019-5736

1023 [\[35\] ](#_page6_x535.80_y528.67)<a name="_page13_x48.80_y601.51"></a>nvd.nist.gov.(2019).*CVE-2019-16884*.Accessed:Sep.29,2024.[Online].<a name="_page13_x309.71_y604.85"></a>1024 Available: https://nvd.nist.gov/vuln/detail/CVE-2019-16884

1025 [\[36\] ](#_page6_x402.68_y564.71)nvd.nist.gov.(2021).*CVE-2021-21284*.Accessed:Sep.29,2024.[Online]. 1026 Available: https://nvd.nist.gov/vuln/detail/CVE-2021-21284

1027 [\[37\] ](#_page6_x477.09_y624.96)<a name="_page13_x48.80_y639.70"></a>etcd.io. (2024). *Etcd.io*. Accessed: Sep. 29, 2024. [Online]. Available:<a name="_page13_x309.71_y641.77"></a>1028 https://etcd.io/docs/v3.5/

1029 [\[38\] ](#_page6_x422.53_y672.78)nvd.nist.gov.(2018).*CVE-2018-16886*.Accessed:Sep.29,2024.[Online]. 1030 Available: https://nvd.nist.gov/vuln/detail/CVE-2018-16886

<a name="_page13_x309.71_y669.73"></a>1031 [\[39\] ](#_page6_x535.80_y672.78)nvd.nist.gov.(2023).*CVE-2023-32082*.Accessed:Sep.29,2024.[Online]. 1032 Available: https://nvd.nist.gov/vuln/detail/CVE-2023-32082

40. P. socket. (2023). *Docs.python.org*. Accessed: Sep. 29, 2024. [Online]. 1033 Available: https://docs.python.org/3/library/socket.html 1034
40. Wired.<a name="_page13_x309.71_y84.44"></a> (2018). *Hack Brief: Hackers Enlisted Tesla’s Public Cloud To* 1035 *Mine Cryptocurrency*. Accessed: Sep. 29, 2024. [Online]. Available: 1036 <a name="_page13_x48.80_y102.47"></a>https://www.wired.com/story/cryptojacking-tesla-amazon-cloud/ 1037
40. Zyxware. (2024). *List of Fortune 500 Companies and Their* 1038 *Websites*. Accessed: Sep. 29, 2024. [Online]. Available: https://www. 1039 <a name="_page13_x48.80_y130.53"></a>zyxware.com/articles/4344/list-of-fortune-500-companies-and-their- 1040 websites 1041
40. S.Lee,T.Hwang,andH.Lee,‘‘Corporatebloggingstrategiesofthefortune<a name="_page13_x309.71_y149.06"></a> 1042 500 companies,’’ *Manage. Decis.*, vol. 44, no. 3, pp. 316–334, Mar. 2006. 1043
40. (2024). *IP Sum*. Accessed: Sep. 29, 2024. [Online]. Available: 1044 https://github.com/stamparm/ipsum 1045
40. (2024).<a name="_page13_x309.71_y187.05"></a> *BlackIP*. Accessed: Sep. 29, 2024. [Online]. Available: 1046 https://github.com/maravento/blackip 1047
40. Z. Durumeric, E. Wustrow, and J. A. Halderman, ‘‘ZMap: Fast Internet- 1048 widescanninganditssecurityapplications,’’in*Proc.22ndUSENIXSecur.* 1049 *Symp. (USENIX Security)*, Aug. 2013, pp. 605–620. 1050
40. dockerdocs.<a name="_page13_x48.80_y241.34"></a><a name="_page13_x309.71_y234.00"></a> (2023). *Dockerdocs*. [Online]. Available: https://docs. 1051 docker.com/engine/swarm/swarm-tutorial/rolling-update/ 1052
40. S.<a name="_page13_x48.80_y260.44"></a> Shin, Z. Xu, Y. Kim, and G. Gu, ‘‘CloudRand: Building heterogeneous 1053 and moving-target network interfaces,’’ in *Proc. 27th Int. Conf. Comput.* 1054 *Commun. Netw. (ICCCN)*, Jul. 2018, pp. 1–11. 1055
40. J.Kim,E.Marin,M.Conti,andS.Shin,‘‘EqualNet:Asecureandpractical<a name="_page13_x48.80_y288.50"></a> 1056 defense for long-term network topology obfuscation,’’ in *Proc. Netw.* 1057 *Distrib. Syst. Secur. Symp.*, 2022, pp. 1–18. 1058
40. J. Kim, J. Nam, S. Lee, V. Yegneswaran, P. Porras, and S. Shin, 1059 ‘‘BottleNet: Hiding network bottlenecks using SDN-based topology 1060 <a name="_page13_x48.80_y326.68"></a>deception,’’ *IEEE Trans. Inf. Forensics Security*, vol. 16, pp. 3138–3153, 1061 2021. 1062
40. A. Duarte and N. Antunes, ‘‘An empirical study of Docker vulnerabilities 1063 and of static code analysis applicability,’’ in *Proc. 8th Latin-Amer.* 1064 *Symp. Dependable Comput. (LADC)*, Oct. 2018, pp. 27–36. 1065
40. K.Brady,S.Moon,T.Nguyen,andJ.Coffman,‘‘Dockercontainersecurity 1066 <a name="_page13_x48.80_y383.96"></a>in cloud computing,’’ in *Proc. 10th Annu. Comput. Commun. Workshop* 1067 *Conf. (CCWC)*, Jan. 2020, pp. 0975–0980. 1068
40. M.<a name="_page13_x48.80_y403.05"></a> Sadun Haq, T. Duc Nguyen, A. Ş. Tosun, F. Vollmer, T. Korkmaz, and 1069 A.-R.Sadeghi,‘‘SoK:AcomprehensiveanalysisandevaluationofDocker 1070 container attack and defense mechanisms,’’ in *Proc. IEEE Symp. Secur.* 1071 *Privacy (SP)*, May 2024, pp. 4573–4590. 1072
40. S.<a name="_page13_x48.80_y441.23"></a> Sultan, I. Ahmad, and T. Dimitriou, ‘‘Container security: Issues, 1073 challenges, and the road ahead,’’ *IEEE Access*, vol. 7, pp. 52976–52996, 1074 2019. 1075
40. X.<a name="_page13_x309.71_y466.11"></a> Li, X. Leng, and Y. Chen, ‘‘Securing serverless computing: Challenges, 1076 solutions, and opportunities,’’ *IEEE Netw.*, vol. 37, no. 2, pp. 166–173, 1077 Apr. 2022. 1078
40. J. Nam, S. Lee, H. Seo, P. Porras, V. Yegneswaran, and S. Shin, ‘‘BAS- 1079 <a name="_page13_x48.80_y507.21"></a>TION: A security enforcement network stack for container networks.,’’ 1080 in *Proc. USENIX Conf. Usenix Annu. Tech. Conf. (USENIX ATC)*, 1081 Jan. 2020, pp. 81–95. 1082
40. M. You, J. Nam, H. Seo, M. Seo, J. Kim, D. Choi, and S. Shin, 1083 ‘‘HardWhale: A hardware-isolated network security enforcement system 1084 for cloud environments,’’ in *Proc. IEEE 44th Int. Conf. Distrib. Comput.* 1085 *Syst. (ICDCS)*, Jul. 2024, pp. 496–507. 1086
40. A.<a name="_page13_x309.71_y567.92"></a> Cui and S. J. Stolfo, ‘‘A quantitative analysis of the insecurity 1087 <a name="_page13_x48.80_y582.42"></a>of embedded network devices: Results of a wide-area scan,’’ in 1088 *Proc. 26th Annu. Comput. Secur. Appl. Conf. (ACSAC)*, Dec. 2010, 1089 pp. 97–106. 1090
40. M. Karl, M. Musch, G. Ma, M. Johns, and S. Lekies, ‘‘No keys 1091 <a name="_page13_x48.80_y620.61"></a>to the kingdom required: A comprehensive investigation of missing 1092 authentication vulnerabilities in the wild,’’ in *Proc. 22nd ACM Internet* 1093 *Meas. Conf.*, Oct. 2022, pp. 619–632. 1094
40. M. You, J. Nam, M. Seo, and S. Shin, ‘‘HELIOS: Hardware-assisted 1095 high-performancesecurityextensionforcloudnetworking,’’in*Proc.ACM* 1096 <a name="_page13_x48.80_y658.79"></a>*Symp. Cloud Comput. (SoCC)*, Oct. 2023, pp. 486–501. 1097
40. M. You, M. Seo, J. Kim, S. Shin, and J. Nam, ‘‘Hyperion: Hardware-based 1098 <a name="_page13_x48.80_y677.88"></a>high-performanceandsecuresystemforcontainernetworks,’’*IEEETrans.* 1099 *Cloud Comput.*, vol. 12, no. 3, pp. 844–858, Sep. 2024. 1100

---

## Authors

![Dongmin Choi](images/threats-in-container-systems-m-r979304/dongmin-choi.png) Dongmin Choi received the B.S. degree from the Department of Computer Science, Chungbuk National University, and the M.S. degree in information security from KAIST. He is currently an Offensive Security Researcher. His research interests include networks and system security.

![Hyunmin Seo](images/threats-in-container-systems-m-r979304/hyunmin-seo.png) Hyunmin Seo received the B.S. and M.S. degreesin electrical engineering from KAIST, where he is currently pursuing the Ph.D. degree with the School of Electrical Engineering. His research interests include programmable network data planes, cyberattack, and cloud security.

![Kwanwoo Kim](images/threats-in-container-systems-m-r979304/kwanwoo-kim.png) Kwanwoo Kim received the B.S. degree in electrical engineering and physics and the M.S. degree in electrical engineering from KAIST, where he is currently pursuing the Ph.D. degree with the School of Electrical Engineering. His research interests include graph modeling and reasoningfordata-drivensecurityandcybersafety in online communities.

![Myoungsung You](images/threats-in-container-systems-m-r979304/myoungsung-you.png) Myoungsung You received the B.S. degree in computer science from Chungbuk National University, and the M.S. degree from the Graduate School of Information Security, KAIST, where he is currently pursuing the Ph.D. degree with the School of Electrical Engineering. His research interests include programmable network data planes, cloud security, and distributed systems.

![Seungwon Shin](images/threats-in-container-systems-m-r979304/seungwon-shin.png) Seungwon Shin (Member,IEEE) received the B.S. and M.S. degrees in electrical and computer engineering from KAIST, and the Ph.D. degree in computer engineering from the Electrical and Computer Engineering Department, Texas A&M University. He is currently an Associate Profes- sor with the School of Electrical Engineering, KAIST, and the Executive Vice President of Sam- sung Electronics. His research interests include software-defined networking security, dark web analysis, and cyber threat intelligence.

![Jinwoo Kim](jinwoo-kim.png) Jinwoo Kim received the B.S. degree in com- puter science and engineering from Chungnam National University, the M.S. degree from the Graduate School of Information Security, KAIST, and the Ph.D. degree from the School of Elec- trical Engineering, KAIST. He is currently an Assistant Professor with the School of Software, Kwangwoon University, Seoul, South Korea. His research interests include investigating security issues with software-defined networks and cloud systems.

---

VOLUME 12, 2024 - 192949
